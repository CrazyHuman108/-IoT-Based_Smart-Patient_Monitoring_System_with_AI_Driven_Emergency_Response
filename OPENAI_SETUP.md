# 🤖 OpenAI API Key Setup

This guide will help you set up your OpenAI API key to enable AI features in the AI-Powered Doctor system.

## Quick Setup

### Option 1: Automatic Setup (Recommended)
Run the setup script from the project root:
```bash
python setup_openai.py
```

### Option 2: Manual Setup

1. **Get your OpenAI API key:**
   - Go to [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
   - Sign in to your OpenAI account
   - Click "Create new secret key"
   - Copy the key (starts with `sk-`)

2. **Create a .env file:**
   Create a file named `.env` in the project root with:
   ```
   OPENAI_API_KEY=your-api-key-here
   ```

3. **Install required packages:**
   ```bash
   pip install openai python-dotenv
   ```

## Testing the Setup

1. Start the backend server:
   ```bash
   cd backend
   python backend.py
   ```

2. Look for this message in the console:
   ```
   ✅ OpenAI integration available and API key is valid
   ```

3. If you see a warning about the API key, check:
   - The API key is correct
   - You have sufficient credits in your OpenAI account
   - The key has the necessary permissions

## Troubleshooting

### "API key not configured" error
- Make sure you have a `.env` file in the project root
- Check that the API key starts with `sk-`
- Restart the backend server after adding the key

### "Invalid API key" error
- Verify the API key is correct
- Check your OpenAI account has credits
- Try generating a new API key

### "OpenAI package not installed" error
- Install the package: `pip install openai`
- Make sure you're using Python 3.7+

## Fallback Mode

If the API key is not configured, the system will work in "fallback mode" with basic analysis features. You'll see a message like:
```
⚠️ OpenAI API key not configured. Please set OPENAI_API_KEY environment variable.
```

## Security Notes

- Never commit your API key to version control
- Keep your API key secure and don't share it
- The `.env` file is already in `.gitignore` to prevent accidental commits

## Cost Information

- OpenAI charges per token used
- The AI analysis feature uses approximately 1000-2000 tokens per analysis
- Check [OpenAI pricing](https://openai.com/pricing) for current rates
- You can set usage limits in your OpenAI account

## Need Help?

If you're still having issues:
1. Check the console output for specific error messages
2. Verify your internet connection
3. Make sure your OpenAI account is active
4. Try the fallback mode to test other features
