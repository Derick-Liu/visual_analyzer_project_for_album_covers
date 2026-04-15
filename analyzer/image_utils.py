import cv2

#讀取圖片與建立分析需要的版本
def load_image_data(image_path):
    cv_img = cv2.imread(image_path)

    #檢查 OpenCV 是否成功讀到圖片
    if cv_img is None:
        print("OpenCV 讀取失敗，請檢查圖片路徑或檔名。")
        return None

    #將 OpenCV 的 BGR 轉成 RGB
    cv_img_rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)

    #轉成灰階
    gray_img = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)

    #轉成 HSV
    hsv_img = cv2.cvtColor(cv_img_rgb, cv2.COLOR_RGB2HSV)

    return {
        "cv_img": cv_img,
        "cv_img_rgb": cv_img_rgb,
        "gray_img": gray_img,
        "hsv_img": hsv_img
    }