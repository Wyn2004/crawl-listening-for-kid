import json
from main import DailyDictationCrawler

def remove_fields(obj, fields_to_remove):
    """Đệ quy xóa các trường không cần thiết"""
    if isinstance(obj, dict):
        # Xóa các trường trong dict hiện tại
        for field in fields_to_remove:
            obj.pop(field, None)
        
        # Đệ quy vào các giá trị
        for key, value in obj.items():
            remove_fields(value, fields_to_remove)
    
    elif isinstance(obj, list):
        # Đệ quy vào từng phần tử trong list
        for item in obj:
            remove_fields(item, fields_to_remove)
    
    return obj

def main():
    print("="*60)
    print("🎯 CRAWL STORIES FOR KIDS")
    print("="*60)
    
    # Khởi tạo crawler với folder video riêng cho kids
    crawler = DailyDictationCrawler(
        mode='download', 
        audio_dir='audio_files',
        video_dir='video_file_kid',
        log_file='stories_for_kids.log'
    )
    
    try:
        # URL và title của category
        category_url = "https://dailydictation.com/exercises/stories-for-kids"
        category_title = "Stories for Kids"
        
        print(f"\n📚 Đang crawl category: {category_title}")
        print(f"🔗 URL: {category_url}")
        
        # Crawl sessions
        sessions = crawler.crawl_category_sessions(category_url, category_title)
        
        if not sessions:
            print("❌ Không tìm thấy sessions")
            return
        
        # Tạo data structure
        category_data = {
            "title": category_title,
            "sessions": sessions
        }
        
        print(f"\n✅ Đã crawl xong!")
        print(f"   Sessions: {len(sessions)}")
        
        # Đếm tổng lessons
        total_lessons = sum(len(session.get('lessons', [])) for session in sessions)
        print(f"   Tổng lessons: {total_lessons}")
        
        # Xóa các trường không cần thiết
        print(f"\n🗑️  Đang xóa các trường không cần thiết...")
        fields_to_remove = [
            'fullTranscription',
            'defaultInput', 
            'solution',
            'hint',
            'hints'
        ]
        
        cleaned_data = remove_fields(category_data, fields_to_remove)
        
        # Lưu file
        output_file = 'stories_for_kids_data.json'
        print(f"\n💾 Đang lưu vào file {output_file}...")
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(cleaned_data, f, ensure_ascii=False, indent=2)
        
        print(f"\n✅ Hoàn thành!")
        print(f"📁 Dữ liệu đã lưu vào: {output_file}")
        print(f"📋 Log chi tiết trong: stories_for_kids.log")
        
        # Hiển thị một số lessons
        print(f"\n📝 Một số lessons:")
        for i, session in enumerate(sessions, 1):
            print(f"\n  Session {i}: {session.get('title', 'N/A')}")
            lessons = session.get('lessons', [])
            for j, lesson in enumerate(lessons[:3], 1):
                lesson_title = lesson.get('title', 'N/A')
                is_video = lesson.get('lessionDetail', {}).get('isVideo', False)
                video_icon = "🎬" if is_video else "🎵"
                print(f"    {j}. {video_icon} {lesson_title}")
            if len(lessons) > 3:
                print(f"    ... và {len(lessons) - 3} lessons khác")
        
    except Exception as e:
        print(f"\n❌ Lỗi: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()

