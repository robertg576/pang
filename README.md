# NetSapiens Phone Number Fetcher

This project pulls phone numbers from the NetSapiens API for the RITEL domain.

## Files

- `requirements.txt` - Python dependencies
- `config.py` - API credentials and configuration
- `test_connection.py` - Test script to verify API connection
- `get_phone_numbers.py` - Main script to pull phone numbers

## Setup Instructions

### Step 1: Install Python dependencies

Copy and paste this command:

```bash
pip install -r requirements.txt
```

### Step 2: Test the API connection

Copy and paste this command:

```bash
python test_connection.py
```

You should see "✓ SUCCESS! API connection is working!"

### Step 3: Get phone numbers

Copy and paste this command:

```bash
python get_phone_numbers.py
```

This will display all phone numbers for the RITEL domain.

## Troubleshooting

If you get an error:
- Make sure you ran `pip install -r requirements.txt` first
- Check that your API key and hostname are correct in `config.py`
- Check your internet connection

## Configuration

Your current configuration (in `config.py`):
- API Key: nss_SLhLHSZoPvqpvyEojOvAC4ak4edChhyUXk6MPr5VSBqkirn038456e94
- Hostname: core1-iad.cloudworxcx.run
- Domain: RITEL
