# Discord Quiz Bot

## Overview

This is a Vietnamese Discord bot that facilitates interactive quiz games within Discord servers. The bot reads questions from a JSON file and presents them to users in an engaging format with multiple choice answers. It uses modern slash commands for better user experience and Discord integration.

## Recent Changes

- **September 15, 2025**: Created bot with 100 Vietnamese quiz questions
- **September 15, 2025**: Implemented slash commands for better compatibility
- **September 15, 2025**: Set up deployment configuration for 24/7 hosting

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Bot Framework
- **Discord.py Library**: Uses the discord.py library with slash commands for bot functionality
- **Command System**: Modern slash commands (/quiz, /ping, /help) for better Discord integration
- **Intents Configuration**: Uses default intents only - no privileged intents required

### Data Management
- **JSON-based Question Storage**: 100 questions stored in `questions.json` file with structured format
- **In-memory Data Loading**: Questions are loaded into memory at startup for fast access during quiz sessions
- **Error Handling**: Robust error handling for missing or malformed question files

### Quiz Logic
- **Customizable Quiz Length**: Users can specify the number of questions (1-20, default 10)
- **Random Question Selection**: Questions are randomly selected from the available pool to ensure variety
- **Input Validation**: Comprehensive validation for question count limits and data availability
- **Async Processing**: Fully asynchronous design for responsive Discord interactions

### User Interface
- **Embed-based Display**: Uses Discord embeds for visually appealing question presentation
- **Emoji Reactions**: Uses 🇦 🇧 🇨 🇩 emoji reactions for answer selection
- **Progress Tracking**: Shows current question number and total questions in the quiz
- **Score Management**: Tracks and displays user scores throughout the quiz session
- **Timeout Handling**: 30-second timer per question with graceful timeout handling

## Deployment

### Production Hosting
- **Deployment Type**: VM deployment for 24/7 operation
- **Runtime**: Python with main_slash.py entry point
- **Environment**: Discord token securely stored in Replit Secrets
- **Status**: Ready for deployment

## External Dependencies

### Core Dependencies
- **discord.py**: Primary Discord API wrapper for bot functionality
- **Python Standard Library**: 
  - `json` for question data parsing
  - `random` for question selection
  - `asyncio` for asynchronous operations
  - `os` for environment and file system operations

### Discord Platform
- **Discord API**: All bot interactions go through Discord's REST API and Gateway
- **Discord Permissions**: Requires basic bot permissions for sending messages and using slash commands
- **Discord Intents**: Uses standard intents only - no privileged intents required

### File System
- **Local JSON Storage**: Depends on local `questions.json` file for quiz content
- **UTF-8 Encoding**: Vietnamese language support through proper encoding handling

## Project Architecture

```
├── main_slash.py          # Main bot file with slash commands (PRODUCTION)
├── main.py               # Alternative with prefix commands (requires privileged intents)
├── questions.json        # 100 Vietnamese quiz questions
└── replit.md            # Project documentation (this file)
```