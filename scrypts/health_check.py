import urllib.request
import urllib.error
import sys

# අපේ App එකේ URL එක
URL = "http://localhost:5000"

def check_health():
    print(f"Checking health of {URL}...")
    try:
        response = urllib.request.urlopen(URL, timeout=5)
        status_code = response.getcode()
        
        if status_code == 200:
            print("✅ SUCCESS: Service is HEALTHY! (HTTP 200 OK)")
            sys.exit(0) # 0 කියන්නේ කිසි ප්‍රශ්නයක් නෑ, Script එක Success
        else:
            print(f"⚠️ WARNING: Unexpected status code {status_code}")
            sys.exit(1)
            
    except urllib.error.URLError as e:
        print(f"❌ ERROR: Service is DOWN or Unreachable! Reason: {e.reason}")
        sys.exit(1) # 1 කියන්නේ Error එකක්, Service එක Down!

if __name__ == '__main__':
    check_health()