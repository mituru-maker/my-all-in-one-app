import streamlit as st
import requests
import secrets
import string
from datetime import datetime
import os
from dotenv import load_dotenv
import time

# CSSスタイルの定義
def set_custom_style():
    st.markdown("""
    <style>
        /* 全体の背景グラデーション - 高級感のある配色 */
        .stApp {
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #7e8ba3 100%);
        }
        
        /* サイドバーのスタイル */
        .css-1d391kg {
            background: linear-gradient(180deg, rgba(30, 60, 114, 0.95) 0%, rgba(42, 82, 152, 0.95) 100%);
            backdrop-filter: blur(10px);
            border-right: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        /* メインコンテナのスタイル - 高級感アップ */
        .main-container {
            background: rgba(255, 255, 255, 0.98);
            border-radius: 20px;
            padding: 30px;
            margin: 20px 0;
            box-shadow: 0 20px 60px rgba(31, 38, 135, 0.3), 0 0 0 1px rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.2);
            position: relative;
            overflow: hidden;
        }
        
        .main-container::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 1px;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.5), transparent);
        }
        
        /* タブのスタイル - 高級感アップ */
        .stTabs [data-baseweb="tab-list"] {
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.1), rgba(255, 255, 255, 0.05));
            border-radius: 15px;
            padding: 8px;
            box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.1);
        }
        
        .stTabs [data-baseweb="tab"] {
            background: linear-gradient(135deg, rgba(173, 216, 230, 0.2), rgba(173, 216, 230, 0.1));
            border-radius: 12px;
            padding: 12px 24px;
            font-weight: 600;
            color: #ffffff;
            transition: all 0.3s ease;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, rgba(135, 206, 235, 0.4), rgba(135, 206, 235, 0.3));
            color: #ffffff;
            box-shadow: 0 4px 12px rgba(135, 206, 235, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.2);
        }
        
        /* ボタンのスタイル - 高級感アップ */
        .stButton > button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 12px 24px;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
            border: 1px solid rgba(255, 255, 255, 0.1);
            position: relative;
            overflow: hidden;
        }
        
        .stButton > button:hover {
            background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
            transform: translateY(-3px);
            box-shadow: 0 12px 35px rgba(102, 126, 234, 0.5);
        }
        
        .stButton > button:active {
            transform: translateY(-1px);
        }
        
        /* 入力フィールドのスタイル - 高級感アップ */
        .stTextInput > div > div > input,
        .stNumberInput > div > div > input {
            background: rgba(255, 255, 255, 0.9);
            border: 2px solid rgba(102, 126, 234, 0.3);
            border-radius: 12px;
            padding: 12px 16px;
            backdrop-filter: blur(10px);
            transition: all 0.3s ease;
        }
        
        .stTextInput > div > div > input:focus,
        .stNumberInput > div > div > input:focus {
            border-color: rgba(102, 126, 234, 0.6);
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        
        /* ヘッダーのスタイル - 高級感アップ */
        .header-title {
            text-align: center;
            color: white;
            font-size: 3rem;
            font-weight: 800;
            text-shadow: 0 4px 8px rgba(0, 0, 0, 0.3), 0 0 20px rgba(255, 255, 255, 0.1);
            margin-bottom: 40px;
            letter-spacing: 2px;
        }
        
        /* サイドバー用スタイル */
        .sidebar-profile {
            text-align: center;
            padding: 20px;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 15px;
            margin-bottom: 20px;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .sidebar-name {
            font-size: 1.5rem;
            font-weight: 700;
            color: #ffffff;
            margin-bottom: 10px;
            text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
        }
        
        .digital-clock {
            font-family: 'Courier New', monospace;
            font-size: 1.8rem;
            font-weight: 700;
            color: #00ff88;
            text-shadow: 0 0 10px rgba(0, 255, 136, 0.5);
            background: rgba(0, 0, 0, 0.3);
            padding: 15px;
            border-radius: 10px;
            border: 1px solid rgba(0, 255, 136, 0.3);
            letter-spacing: 2px;
        }
        
        /* カードスタイル - 高級感アップ */
        .weather-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 20px;
            padding: 25px;
            margin: 20px 0;
            box-shadow: 0 15px 35px rgba(31, 38, 135, 0.4), 0 0 0 1px rgba(255, 255, 255, 0.1);
            position: relative;
            overflow: hidden;
        }
        
        .weather-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 1px;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.5), transparent);
        }
        
        .todo-item {
            background: linear-gradient(135deg, rgba(102, 126, 234, 0.05), rgba(118, 75, 162, 0.05));
            border-left: 4px solid #667eea;
            padding: 18px;
            margin: 12px 0;
            border-radius: 12px;
            transition: all 0.3s ease;
            border: 1px solid rgba(102, 126, 234, 0.1);
            position: relative;
        }
        
        .todo-item:hover {
            background: linear-gradient(135deg, rgba(102, 126, 234, 0.1), rgba(118, 75, 162, 0.1));
            transform: translateX(8px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.2);
        }
        
        /* パスワード表示エリア - 高級感アップ */
        .password-display {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 25px;
            border-radius: 15px;
            font-family: 'Courier New', monospace;
            font-size: 1.3rem;
            text-align: center;
            margin: 20px 0;
            box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4), 0 0 0 1px rgba(255, 255, 255, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.1);
            position: relative;
            overflow: hidden;
        }
        
        .password-display::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 1px;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.5), transparent);
        }
    </style>
    """, unsafe_allow_html=True)

# 天気情報を取得する関数
def get_weather(city="Tokyo"):
    # OpenWeatherMap APIの無料版を使用（APIキーが必要）
    # ここではモックデータを返します
    weather_data = {
        "Tokyo": {"temp": 22, "description": "晴れ", "humidity": 65, "wind": 3.5},
        "Osaka": {"temp": 24, "description": "曇り", "humidity": 70, "wind": 2.8},
        "Nagoya": {"temp": 20, "description": "雨", "humidity": 80, "wind": 4.2},
    }
    
    if city in weather_data:
        return weather_data[city]
    else:
        return {"temp": 18, "description": "不明", "humidity": 60, "wind": 3.0}

# パスワード生成関数
def generate_password(length=12, use_uppercase=True, use_lowercase=True, use_digits=True, use_symbols=True):
    characters = ""
    if use_lowercase:
        characters += string.ascii_lowercase
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    if not characters:
        return "文字種を選択してください"
    
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password

# メインアプリ
def main():
    # カスタムCSSを適用
    set_custom_style()
    
    # サイドバーの設定
    with st.sidebar:
        st.markdown('<div class="sidebar-profile">', unsafe_allow_html=True)
        
        # プロフィール情報
        st.markdown('<div class="sidebar-name">👤 mituru-maker</div>', unsafe_allow_html=True)
        
        # デジタル時計
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        st.markdown(f'<div class="digital-clock">{current_time}</div>', unsafe_allow_html=True)
        
        # 時間を毎秒更新
        if 'last_update' not in st.session_state:
            st.session_state.last_update = time.time()
        
        current_time_sec = time.time()
        if current_time_sec - st.session_state.last_update >= 1:
            st.session_state.last_update = current_time_sec
            st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # 追加情報
        st.markdown("---")
        st.markdown("### 📊 アプリ情報")
        st.markdown("- **バージョン**: 1.0.0")
        st.markdown("- **最終更新**: 2025-01-15")
        st.markdown("- **開発者**: mituru-maker")
        
        # ステータス
        st.markdown("### 🎯 ステータス")
        if 'todos' in st.session_state:
            completed = sum(1 for todo in st.session_state.todos if todo["completed"])
            total = len(st.session_state.todos)
            st.markdown(f"- **TODO進捗**: {completed}/{total}")
        else:
            st.markdown("- **TODO進捗**: 0/0")
    
    # メインコンテンツ
    # タイトル
    st.markdown('<h1 class="header-title">🌟 マイダッシュボード 🌟</h1>', unsafe_allow_html=True)
    
    # タブを作成
    tab1, tab2, tab3 = st.tabs(["🌤️ お天気", "📝 TODO", "🔐 パスワード生成"])
    
    # お天気タブ
    with tab1:
        st.markdown('<div class="main-container">', unsafe_allow_html=True)
        st.markdown("### 🌤️ お天気情報")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            city = st.selectbox("都市を選択してください", ["Tokyo", "Osaka", "Nagoya", "Other"])
            
            if city == "Other":
                custom_city = st.text_input("都市名を入力してください")
                if custom_city:
                    city = custom_city
            
            if st.button("天気を取得"):
                weather = get_weather(city)
                
                st.markdown(f'''
                <div class="weather-card">
                    <h3>📍 {city}</h3>
                    <h2>{weather["temp"]}°C</h2>
                    <p>{weather["description"]}</p>
                    <div style="display: flex; justify-content: space-between; margin-top: 15px;">
                        <span>💧 湿度: {weather["humidity"]}%</span>
                        <span>💨 風速: {weather["wind"]} m/s</span>
                    </div>
                </div>
                ''', unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div style="background: rgba(135, 206, 235, 0.1); padding: 15px; border-radius: 10px;">
                <h4>📝 天気ヒント</h4>
                <p>• 晴れの日：外で活動するのに最適！</p>
                <p>• 曇りの日：散歩にちょうど良い</p>
                <p>• 雨の日：室内でリラックス</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # TODOタブ
    with tab2:
        st.markdown('<div class="main-container">', unsafe_allow_html=True)
        st.markdown("### 📝 TODOリスト")
        
        # セッション状態の初期化
        if 'todos' not in st.session_state:
            st.session_state.todos = []
        
        # TODO追加フォーム
        with st.form("add_todo"):
            col1, col2 = st.columns([3, 1])
            with col1:
                new_todo = st.text_input("新しいTODOを追加", placeholder="例：買い物に行く")
            with col2:
                submitted = st.form_submit_button("追加", use_container_width=True)
            
            if submitted and new_todo:
                todo_item = {
                    "id": len(st.session_state.todos),
                    "text": new_todo,
                    "completed": False,
                    "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
                }
                st.session_state.todos.append(todo_item)
                st.rerun()
        
        # TODOリスト表示
        if st.session_state.todos:
            st.markdown("#### 📋 TODO一覧")
            
            for i, todo in enumerate(st.session_state.todos):
                col1, col2, col3 = st.columns([1, 4, 1])
                
                with col1:
                    completed = st.checkbox("", key=f"check_{i}", value=todo["completed"])
                    if completed != todo["completed"]:
                        st.session_state.todos[i]["completed"] = completed
                        st.rerun()
                
                with col2:
                    style = "text-decoration: line-through; opacity: 0.6;" if todo["completed"] else ""
                    st.markdown(f'''
                    <div class="todo-item">
                        <div style="{style}">
                            <strong>{todo["text"]}</strong>
                            <br><small>🕒 {todo["created_at"]}</small>
                        </div>
                    </div>
                    ''', unsafe_allow_html=True)
                
                with col3:
                    if st.button("🗑️", key=f"delete_{i}"):
                        st.session_state.todos.pop(i)
                        st.rerun()
            
            # 進捗表示
            completed_count = sum(1 for todo in st.session_state.todos if todo["completed"])
            total_count = len(st.session_state.todos)
            progress = completed_count / total_count if total_count > 0 else 0
            
            st.markdown(f"### 📊 進捗状況")
            st.progress(progress)
            st.markdown(f"<p style='text-align: center;'>{completed_count} / {total_count} 完了</p>", unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style='text-align: center; padding: 40px; opacity: 0.7;'>
                <h3>📝 TODOがまだありません</h3>
                <p>上記のフォームから最初のTODOを追加しましょう！</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # パスワード生成タブ
    with tab3:
        st.markdown('<div class="main-container">', unsafe_allow_html=True)
        st.markdown("### 🔐 パスワード生成器")
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown("#### ⚙️ 設定")
            
            length = st.slider("パスワード長さ", min_value=8, max_value=32, value=16)
            
            use_uppercase = st.checkbox("大文字 (A-Z)", value=True)
            use_lowercase = st.checkbox("小文字 (a-z)", value=True)
            use_digits = st.checkbox("数字 (0-9)", value=True)
            use_symbols = st.checkbox("記号 (!@#$%^&*)", value=True)
            
            if st.button("🎲 パスワードを生成", use_container_width=True):
                password = generate_password(length, use_uppercase, use_lowercase, use_digits, use_symbols)
                st.session_state.generated_password = password
        
        with col2:
            st.markdown("#### 🔑 生成されたパスワード")
            
            if 'generated_password' in st.session_state:
                st.markdown(f'''
                <div class="password-display">
                    {st.session_state.generated_password}
                </div>
                ''', unsafe_allow_html=True)
                
                if st.button("📋 コピー", use_container_width=True):
                    st.write("クリップボードにコピーしました！（ブラウザの機能を使用してください）")
            else:
                st.markdown("""
                <div style='text-align: center; padding: 40px; opacity: 0.7;'>
                    <h3>🔐 パスワードを生成</h3>
                    <p>左側の設定でパスワードを生成しましょう！</p>
                </div>
                """, unsafe_allow_html=True)
        
        # パスワード強度チェック
        if 'generated_password' in st.session_state:
            password = st.session_state.generated_password
            strength = 0
            
            if len(password) >= 12:
                strength += 1
            if any(c.isupper() for c in password):
                strength += 1
            if any(c.islower() for c in password):
                strength += 1
            if any(c.isdigit() for c in password):
                strength += 1
            if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
                strength += 1
            
            strength_levels = ["非常に弱い", "弱い", "普通", "強い", "非常に強い"]
            strength_colors = ["red", "orange", "yellow", "lightgreen", "green"]
            
            st.markdown("#### 🛡️ パスワード強度")
            st.markdown(f"""
            <div style='padding: 10px; background-color: {strength_colors[strength-1]}; 
                        color: white; border-radius: 8px; text-align: center; font-weight: bold;'>
                {strength_levels[strength-1]}
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
