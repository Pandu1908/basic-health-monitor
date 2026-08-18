# Basic Health Monitor

heart_rate = int(input("Enter heart rate (BPM): "))
temperature = float(input("Enter body temperature (°C): "))

print("\n❤️ HEALTH REPORT")

if heart_rate < 60 or heart_rate > 100:
    print("⚠️ Heart rate is outside the typical resting range.")
else:
    print("✅ Heart rate is within the typical resting range.")

if temperature >= 38:
    print("🌡️ Temperature is high.")
else:
    print("✅ Temperature is not high.")

print("📌 This is only a basic educational check.")
