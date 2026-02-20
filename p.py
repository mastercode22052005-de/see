import cv2
import time
from agora_token_builder import RtcTokenBuilder

# 1. البيانات من الصور التي أرفقتها
APP_ID = '98082b16602a4bf2b8cfb071ef327c2a' 
# الصق هنا الكود الذي نسخته من خانة Primary Certificate في الصورة الأخيرة
APP_CERTIFICATE = '71a48c612ace46e5913fba36f553836c' 
CHANNEL_NAME = 'test_room'

# 2. وظيفة إنشاء التوكن
def generate_agora_token():
    expiration_time_in_seconds = 3600
    current_timestamp = int(time.time())
    privilege_expired_ts = current_timestamp + expiration_time_in_seconds
    
    token = RtcTokenBuilder.buildTokenWithUid(
        APP_ID, APP_CERTIFICATE, CHANNEL_NAME, 0, 1, privilege_expired_ts
    )
    return token

# 3. تشغيل الكاميرا وتوليد البيانات
token = generate_agora_token()
print(f"\n✅ تم إنشاء التوكن بنجاح!")
print(f"Token: {token}")
print(f"Channel: {CHANNEL_NAME}")
print("-" * 30)

cap = cv2.VideoCapture(0)
print("جاري فتح الكاميرا محلياً... اضغط 'q' للإغلاق")

while True:
    ret, frame = cap.read()
    if not ret: break
    
    # إضافة معلومات البث على الشاشة
    cv2.putText(frame, f"Channel: {CHANNEL_NAME}", (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    
    cv2.imshow('Local Preview (Python 3.14)', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()