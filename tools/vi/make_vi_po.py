# Tao ban dich tieng Viet (poqm/vi/gcompris_qt.po) cho Mina kham pha.
# Dung ban dich tieng Phap lam khuon (de lay day du cac cau goc tieng Anh).
# Cau co trong bang VI duoi day -> dung ban dich tieng Viet.
# Cau con lai co chu "GCompris" -> giu tieng Anh nhung doi ten thanh "Mina khám phá".
# Cau con lai khac -> de trong (app tu hien tieng Anh).
import os
import polib

APP = "Mina khám phá"

VI = {
    # Hop thoai chao mung, lan dau mo app
    "Welcome to GCompris!": "Chào mừng con đến với Mina khám phá!",
    "You are running GCompris for the first time.": "Đây là lần đầu tiên Mina khám phá được mở trên máy này.",
    "You should verify that your application settings especially your language is set correctly. You can do this in the Configuration dialog.":
        "Bố mẹ hãy kiểm tra phần cài đặt, nhất là ngôn ngữ, trong mục Cấu hình (biểu tượng cờ lê).",
    "Have Fun!": "Chúc con học vui!",
    "Your current language is %1 (%2).": "Ngôn ngữ hiện tại: %1 (%2).",
    "GCompris has been updated! Here are the new changes:<br/>": "Mina khám phá vừa được cập nhật! Các thay đổi mới:<br/>",
    "Do you want to automatically download or update the following external assets when starting GCompris?":
        "Có tự động tải hoặc cập nhật các tài nguyên sau mỗi khi mở Mina khám phá không?",
    "Voices for your language": "Giọng đọc theo ngôn ngữ",
    "Full word image set": "Bộ hình ảnh từ vựng đầy đủ",
    "Background music": "Nhạc nền",
    "Yes": "Có",
    "No": "Không",
    "OK": "Đồng ý",
    "Cancel": "Hủy",
    "Apply": "Áp dụng",
    "Some activities have new dataset available. Do you want to reset their dataset selection?":
        "Một số hoạt động có bộ dữ liệu mới. Có đặt lại lựa chọn bộ dữ liệu cho các hoạt động này không?",
    "The following activities do not have any active datasets! All of their datasets will be reactivated.":
        "Các hoạt động sau chưa bật bộ dữ liệu nào! Toàn bộ dữ liệu của chúng sẽ được bật lại.",
    "Do you really want to quit GCompris?": "Con có muốn thoát Mina khám phá không?",
    # Menu chinh
    "GCompris Main Menu": "Màn hình chính Mina khám phá",
    "Select an activity to run it.": "Chọn một hoạt động để bắt đầu chơi.",
    "GCompris is a high quality educational software suite, including a large number of activities for children aged 2 to 10.":
        "Mina khám phá (dựa trên GCompris) là bộ phần mềm giáo dục với rất nhiều hoạt động cho trẻ từ 2 đến 10 tuổi.",
    "Some of the activities are game orientated, but still educational.": "Nhiều hoạt động là trò chơi nhưng vẫn mang tính học tập.",
    "Home - Exit an activity, go back to menu (Ctrl+W or Escape key)": "Ngôi nhà - Thoát hoạt động, quay về màn hình chính",
    "Arrows - Display the current level. Click to select another level": "Mũi tên - Cấp độ hiện tại. Bấm để chọn cấp độ khác",
    "Lips - Repeat the question": "Đôi môi - Nghe lại câu hỏi",
    "Question Mark - Help": "Dấu hỏi - Trợ giúp",
    "Reload - Start the activity from the beginning again": "Vòng tròn mũi tên - Chơi lại từ đầu",
    "Tool - The configuration menu": "Cờ lê - Cấu hình",
    "Three lines - The activity settings menu": "Ba gạch - Cài đặt của hoạt động",
    "G - About GCompris": "G - Giới thiệu Mina khám phá",
    "Quit - Quit GCompris (Ctrl+Q)": "Thoát - Đóng Mina khám phá",
    "The stars show suitable age groups for each activity:": "Ngôi sao cho biết độ tuổi phù hợp của mỗi hoạt động:",
    "1, 2 or 3 yellow stars - from 2 to 6 years old": "1, 2 hoặc 3 sao vàng - từ 2 đến 6 tuổi",
    "1, 2 or 3 red stars - 7 years and up": "1, 2 hoặc 3 sao đỏ - từ 7 tuổi trở lên",
    "Put your favorite activities here by clicking on the sun at the top right of that activity.":
        "Bấm vào hình mặt trời ở góc trên bên phải mỗi hoạt động để đưa hoạt động yêu thích vào đây.",
    "Search specific activities": "Tìm hoạt động",
    "Activity Settings": "Cài đặt hoạt động",
    "Logic": "Tư duy",
    "Fine Arts": "Mỹ thuật",
    "Music": "Âm nhạc",
    "Experiment": "Thí nghiệm",
    "History": "Lịch sử",
    "Geography": "Địa lý",
    "Numeration": "Đếm số",
    "Arithmetic": "Tính toán",
    "Measures": "Đo lường",
    "Letters": "Chữ cái",
    "Words": "Từ ngữ",
    "Vocabulary": "Từ vựng",
    "You selected a new locale, do you want to download the corresponding sound files now?":
        "Đã chọn ngôn ngữ mới. Có tải giọng đọc tương ứng ngay bây giờ không?",
    # Cau hinh (co le)
    "Your system default": "Theo ngôn ngữ của máy",
    "GCompris' language": "Ngôn ngữ của Mina khám phá",
    "Difficulty filter": "Lọc theo độ khó",
    "Language selector": "Chọn ngôn ngữ",
    "Enable automatic downloads/updates of external assets": "Tự động tải/cập nhật tài nguyên bên ngoài",
    "Localized voices": "Giọng đọc theo ngôn ngữ",
    "Check for updates": "Kiểm tra cập nhật",
    "Download": "Tải về",
    "Enable audio voices": "Bật giọng đọc",
    "Enable audio effects": "Bật hiệu ứng âm thanh",
    "Audio effects volume": "Âm lượng hiệu ứng",
    "Download background music": "Tải nhạc nền",
    "Enable background music": "Bật nhạc nền",
    "Background Music": "Nhạc nền",
    "Not playing": "Không phát",
    "Introduction music": "Nhạc mở đầu",
    "Background music volume": "Âm lượng nhạc nền",
    "Full word image set is installed": "Đã có bộ hình ảnh từ vựng đầy đủ",
    "Full word image set is not installed": "Chưa có bộ hình ảnh từ vựng đầy đủ",
    "Download full word image set": "Tải bộ hình ảnh từ vựng đầy đủ",
    "Fullscreen": "Toàn màn hình",
    "Virtual Keyboard": "Bàn phím ảo",
    "The activity section menu is visible": "Hiện thanh danh mục hoạt động",
    "Ask for confirmation to exit": "Hỏi lại trước khi thoát",
    "Font selector": "Chọn phông chữ",
    "Font size": "Cỡ chữ",
    "Default": "Mặc định",
    "Font Capitalization": "Kiểu chữ hoa/thường",
    "Font letter spacing": "Khoảng cách chữ",
    "Mixed case (default)": "Hoa và thường (mặc định)",
    "All uppercase": "Toàn chữ hoa",
    "All lowercase": "Toàn chữ thường",
    "Disable the background music if you don't want to play them.": "Tắt nhạc nền nếu không muốn nghe.",
    "Now Playing:": "Đang phát:",
    # Gioi thieu (giu ghi cong GCompris va KDE)
    "About GCompris": "Giới thiệu Mina khám phá",
    "License": "Giấy phép",
    "GCompris %1": "Mina khám phá (GCompris %1)",
    "Based on Qt %1 and %2": "Dựa trên Qt %1 và %2",
    "GCompris Home Page: https://gcompris.net": "Mina khám phá được xây dựng từ GCompris: https://gcompris.net",
    "<b>GCompris</b> is a Free Software developed within the KDE community.":
        "<b>Mina khám phá</b> là bản sửa đổi tiếng Việt của <b>GCompris</b>, phần mềm tự do do cộng đồng KDE phát triển.",
    # Tro giup trong hoat dong
    "Author:": "Tác giả:",
    "Prerequisite:": "Yêu cầu:",
    "Goal:": "Mục tiêu:",
    "Manual:": "Hướng dẫn:",
    "Credit:": "Ghi công:",
    "Section:": "Mục:",
    # Tai du lieu
    "Downloading...": "Đang tải...",
    "Background": "Chạy nền",
    "Abort": "Dừng",
    "Download error (code: %1): %2": "Lỗi tải (mã: %1): %2",
    "Your download finished successfully. The data files are now available.": "Đã tải xong. Dữ liệu đã sẵn sàng.",
    "Restart any currently active activity.": "Hãy mở lại hoạt động đang chơi.",
    "Your local data files are up-to-date.": "Dữ liệu trên máy đã là bản mới nhất.",
}


def rename(text):
    return text.replace("GCompris'", APP).replace("GCompris", APP)


def main(src, dst):
    po = polib.pofile(src)
    po.metadata["Language"] = "vi"
    po.metadata["Language-Team"] = "Mina kham pha"
    po.metadata["Plural-Forms"] = "nplurals=1; plural=0;"
    done = renamed = 0
    for e in po:
        if e.obsolete:
            continue
        if "fuzzy" in e.flags:
            e.flags.remove("fuzzy")
        if e.msgid in VI:
            text = VI[e.msgid]
            done += 1
        elif "GCompris" in e.msgid:
            text = rename(e.msgid)
            renamed += 1
        else:
            text = ""
        if e.msgid_plural:
            if not text and "GCompris" in e.msgid_plural:
                text = rename(e.msgid_plural)
            e.msgstr_plural = {0: text}
        else:
            e.msgstr = text
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    po.save(dst)
    print("Dich tieng Viet:", done, "cau; doi ten:", renamed, "cau; tong:", len(po))


if __name__ == "__main__":
    main("poqm/fr/gcompris_qt.po", "poqm/vi/gcompris_qt.po")
