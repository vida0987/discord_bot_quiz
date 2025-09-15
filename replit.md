# Discord Quiz Bot

## Overview

This is a Vietnamese Discord bot that facilitates interactive quiz games within Discord servers. The bot reads questions from a JSON file and presents them to users in an engaging format with multiple choice answers. It supports both traditional prefix commands (`!quiz`) and modern slash commands (`/quiz`) for better user experience and Discord integration.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Bot Framework
- **Discord.py Library**: Uses the discord.py library with the commands extension for bot functionality
- **Command System**: Dual command support with both prefix commands (`!`) and slash commands for flexibility
- **Intents Configuration**: Uses default intents with message_content for prefix commands, while slash commands work without privileged intents

### Data Management
- **JSON-based Question Storage**: Questions are stored in a `questions.json` file with structured format containing questions, multiple choice options, and answers
- **In-memory Data Loading**: Questions are loaded into memory at startup for fast access during quiz sessions
- **Error Handling**: Robust error handling for missing or malformed question files

### Quiz Logic
- **Customizable Quiz Length**: Users can specify the number of questions (1-20, default 10)
- **Random Question Selection**: Questions are randomly selected from the available pool to ensure variety
- **Input Validation**: Comprehensive validation for question count limits and data availability
- **Async Processing**: Fully asynchronous design for responsive Discord interactions

### User Interface
- **Embed-based Display**: Uses Discord embeds for visually appealing question presentation
- **Interactive Elements**: Supports reaction-based or button-based answer selection
- **Progress Tracking**: Shows current question number and total questions in the quiz
- **Score Management**: Tracks and displays user scores throughout the quiz session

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
- **Discord Intents**: Uses message content intent for prefix commands, standard intents for slash commands

### File System
- **Local JSON Storage**: Depends on local `questions.json` file for quiz content
- **UTF-8 Encoding**: Vietnamese language support through proper encoding handling