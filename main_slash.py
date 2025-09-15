import discord
from discord.ext import commands
import json
import random
import asyncio
import os

# Cấu hình bot với basic intents (không cần privileged intents)
intents = discord.Intents.default()
# Không cần message_content intent cho slash commands
bot = commands.Bot(command_prefix='!', intents=intents)

# Load câu hỏi từ file JSON
try:
    with open('questions.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        all_questions = data['questions']
    print(f"✅ Đã tải {len(all_questions)} câu hỏi thành công!")
except FileNotFoundError:
    print("❌ Lỗi: Không tìm thấy file questions.json")
    all_questions = []
except json.JSONDecodeError:
    print("❌ Lỗi: File questions.json không đúng định dạng")
    all_questions = []

@bot.event
async def on_ready():
    print(f'🤖 {bot.user} đã sẵn sàng!')
    if bot.user:
        print(f'📋 ID Bot: {bot.user.id}')
    print(f'📚 Số câu hỏi có sẵn: {len(all_questions)}')
    
    # Đồng bộ slash commands
    try:
        synced = await bot.tree.sync()
        print(f"🔄 Đã đồng bộ {len(synced)} slash command(s)")
    except Exception as e:
        print(f"❌ Lỗi đồng bộ commands: {e}")
    
    print('=' * 50)

@bot.tree.command(name="quiz", description="Bắt đầu quiz với số câu hỏi tùy chọn (1-20, mặc định 10)")
async def quiz_slash(interaction: discord.Interaction, num_questions: int = 10):
    """Slash command cho quiz"""
    
    # Kiểm tra số câu hỏi hợp lệ
    if num_questions < 1:
        await interaction.response.send_message("❌ Số câu hỏi phải lớn hơn 0!", ephemeral=True)
        return
    elif num_questions > len(all_questions):
        await interaction.response.send_message(f"❌ Chỉ có {len(all_questions)} câu hỏi. Vui lòng chọn số nhỏ hơn!", ephemeral=True)
        return
    elif num_questions > 20:
        await interaction.response.send_message("❌ Tối đa 20 câu hỏi mỗi lần quiz!", ephemeral=True)
        return
    
    if len(all_questions) < num_questions:
        await interaction.response.send_message(f"❌ Không có đủ câu hỏi để bắt đầu quiz. Cần ít nhất {num_questions} câu hỏi.", ephemeral=True)
        return
    
    # Thông báo bắt đầu quiz
    start_embed = discord.Embed(
        title="🎯 Quiz Bắt Đầu!",
        description=f"Chuẩn bị cho {num_questions} câu hỏi. Bạn có 30 giây cho mỗi câu!",
        color=discord.Color.green()
    )
    start_embed.add_field(name="📝 Hướng dẫn", value="Chọn đáp án bằng cách click vào emoji 🇦 🇧 🇨 🇩", inline=False)
    
    await interaction.response.send_message(embed=start_embed)
    await asyncio.sleep(2)
    
    # Chọn ngẫu nhiên câu hỏi
    selected_questions = random.sample(all_questions, num_questions)
    score = 0
    correct_answers = []
    wrong_answers = []
    
    for i, q in enumerate(selected_questions, 1):
        # Tạo embed cho câu hỏi
        embed = discord.Embed(
            title=f"❓ Câu hỏi {i}/{num_questions}",
            description=q['question'],
            color=discord.Color.blue()
        )
        
        # Thêm các lựa chọn với emoji
        options_text = ""
        for option, text in q['options'].items():
            emoji = {'A': '🇦', 'B': '🇧', 'C': '🇨', 'D': '🇩'}[option]
            options_text += f"{emoji} **{option}.** {text}\n"
        
        embed.add_field(name="📋 Các lựa chọn:", value=options_text, inline=False)
        embed.set_footer(text=f"⏰ Thời gian: 30 giây | 🎯 Điểm hiện tại: {score}")
        
        # Gửi câu hỏi
        question_msg = await interaction.followup.send(embed=embed)
        
        # Thêm reactions cho các lựa chọn
        if question_msg:
            for emoji in ['🇦', '🇧', '🇨', '🇩']:
                await question_msg.add_reaction(emoji)
        
        # Chờ phản hồi từ người chơi
        def check(reaction, user):
            return (user == interaction.user and 
                   str(reaction.emoji) in ['🇦', '🇧', '🇨', '🇩'] and 
                   question_msg and reaction.message.id == question_msg.id)
        
        try:
            reaction, user = await bot.wait_for('reaction_add', timeout=30.0, check=check)
        except asyncio.TimeoutError:
            timeout_embed = discord.Embed(
                title="⏰ Hết thời gian!",
                description=f"Đáp án đúng là: **{q['correct_answer']}. {q['options'][q['correct_answer']]}**",
                color=discord.Color.orange()
            )
            await interaction.followup.send(embed=timeout_embed)
            wrong_answers.append({
                'question': q['question'],
                'correct': q['correct_answer'],
                'correct_text': q['options'][q['correct_answer']],
                'user_answer': "Không trả lời"
            })
            continue
        
        # Xác định đáp án người dùng chọn
        emoji_to_option = {'🇦': 'A', '🇧': 'B', '🇨': 'C', '🇩': 'D'}
        user_answer = emoji_to_option.get(str(reaction.emoji), '')
        
        # Kiểm tra đáp án
        if user_answer == q['correct_answer']:
            score += 1
            correct_embed = discord.Embed(
                title="✅ Chính xác!",
                description=f"Đáp án **{user_answer}** là đúng!",
                color=discord.Color.green()
            )
            await interaction.followup.send(embed=correct_embed)
            correct_answers.append({
                'question': q['question'],
                'answer': q['options'][q['correct_answer']]
            })
        else:
            wrong_embed = discord.Embed(
                title="❌ Sai rồi!",
                description=f"Bạn chọn: **{user_answer}. {q['options'][user_answer]}**\nĐáp án đúng: **{q['correct_answer']}. {q['options'][q['correct_answer']]}**",
                color=discord.Color.red()
            )
            await interaction.followup.send(embed=wrong_embed)
            wrong_answers.append({
                'question': q['question'],
                'correct': q['correct_answer'],
                'correct_text': q['options'][q['correct_answer']],
                'user_answer': f"{user_answer}. {q['options'][user_answer]}"
            })
        
        # Chờ 2 giây trước câu hỏi tiếp theo
        if i < num_questions:
            await asyncio.sleep(2)
    
    # Tính điểm phần trăm
    percentage = round((score / num_questions) * 100, 1)
    
    # Xác định màu và đánh giá
    if percentage >= 90:
        color = discord.Color.gold()
        rating = "🏆 Xuất sắc!"
    elif percentage >= 70:
        color = discord.Color.green()
        rating = "🎉 Tốt!"
    elif percentage >= 50:
        color = discord.Color.orange()
        rating = "📚 Khá!"
    else:
        color = discord.Color.red()
        rating = "💪 Cần cố gắng thêm!"
    
    # Hiển thị kết quả cuối cùng
    result_embed = discord.Embed(
        title="📊 Kết Quả Quiz",
        description=f"**{rating}**\n\n🎯 **Điểm số:** {score}/{num_questions} ({percentage}%)",
        color=color
    )
    
    if score > 0:
        result_embed.add_field(
            name="✅ Câu trả lời đúng",
            value=f"{score} câu",
            inline=True
        )
    
    if len(wrong_answers) > 0:
        result_embed.add_field(
            name="❌ Câu trả lời sai",
            value=f"{len(wrong_answers)} câu",
            inline=True
        )
    
    result_embed.set_footer(text="Cảm ơn bạn đã tham gia quiz! Sử dụng /quiz để chơi lại")
    await interaction.followup.send(embed=result_embed)

@bot.tree.command(name="ping", description="Kiểm tra độ trễ của bot")
async def ping_slash(interaction: discord.Interaction):
    """Slash command kiểm tra ping"""
    latency = round(bot.latency * 1000)
    embed = discord.Embed(
        title="🏓 Pong!",
        description=f"Độ trễ: **{latency}ms**",
        color=discord.Color.blue()
    )
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="help", description="Hiển thị hướng dẫn sử dụng bot")
async def help_slash(interaction: discord.Interaction):
    """Slash command hướng dẫn"""
    help_embed = discord.Embed(
        title="📚 Hướng Dẫn Quiz Bot",
        description="Bot quiz với 100 câu hỏi tiếng Việt!",
        color=discord.Color.purple()
    )
    
    help_embed.add_field(
        name="🎯 /quiz [số]",
        value="Bắt đầu quiz với số câu hỏi tùy chọn (1-20, mặc định 10)\nVí dụ: `/quiz 15`",
        inline=False
    )
    
    help_embed.add_field(
        name="🏓 /ping",
        value="Kiểm tra độ trễ của bot",
        inline=False
    )
    
    help_embed.add_field(
        name="❓ /help",
        value="Hiển thị hướng dẫn này",
        inline=False
    )
    
    help_embed.add_field(
        name="📝 Cách chơi:",
        value="• Sử dụng lệnh `/quiz` để bắt đầu\n• Click vào emoji 🇦 🇧 🇨 🇩 để chọn đáp án\n• Bạn có 30 giây cho mỗi câu hỏi\n• Xem kết quả cuối quiz!",
        inline=False
    )
    
    help_embed.set_footer(text="Chúc bạn chơi vui vẻ! 🎉")
    await interaction.response.send_message(embed=help_embed)

# Chạy bot
if __name__ == "__main__":
    token = os.environ.get('DISCORD_TOKEN')
    if not token:
        print("❌ Lỗi: Không tìm thấy DISCORD_TOKEN trong biến môi trường!")
        print("📝 Vui lòng thêm Discord Bot Token vào Secrets với tên 'DISCORD_TOKEN'")
    else:
        print("🚀 Đang khởi động bot với slash commands...")
        try:
            bot.run(token)
        except discord.LoginFailure:
            print("❌ Lỗi đăng nhập: Token Discord không hợp lệ!")
        except Exception as e:
            print(f"❌ Lỗi khởi động bot: {e}")