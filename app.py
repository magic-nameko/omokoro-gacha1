import streamlit as st 
import random 

# ページの設定 
st.set_page_config( 
    page_title="オモコロチャンネル 終了画面ガチャ", 
    page_icon="🎰", 
    layout="centered" 
) 

# --- 2000年代風個人ホームページカスタムCSSの適用 --- 
st.markdown(""" 
<style> 
    /* 基本フォントをMS Pゴシック・アライアンス風に強制 */
    @import url('https://fonts.googleapis.com/css2?family=M+PLUS+1p:wght@400;900&display=swap');
    
    .stApp { 
        background-color: #98fad9; /* 伝統の紺色背景 */
        color: #ffffff; 
        font-family: "MS PGothic", "Osaka", "M PLUS 1p", sans-serif;
    } 

    /* デジタル電光掲示板の土台 */
    .main-title { 
        font-size: 1.8rem !important; 
        font-weight: 900 !important; 
        color: #00ff00; 
        font-family: monospace; 
        background-color: #000000; 
        border: 2px solid #00ff00; 
        padding: 5px 0; 
        margin-bottom: 1rem; 
        overflow: hidden; 
        white-space: nowrap; 
    } 

    /* 3つのテキスト塊を隙間なく横一列に合体させる */
    .main-title > span {
        display: inline-flex;
        width: max-content;
        animation: marquee-infinite 6s linear infinite; /* 数値を小さくすると速くなります */
    }

    /* 中にある3つの塊それぞれの設定 */
    .main-title > span > span {
        display: inline-block;
        flex-shrink: 0;
    }

    /* 完全に隙間なく無限ループさせるアニメーション */
    @keyframes marquee-infinite {
        0% { transform: translate3d(0, 0, 0); }
        100% { transform: translate3d(-33.3333%, 0, 0); } /* 3分の1進んだ瞬間に一瞬で0%に戻る */
    }

    /* 2行目のタイトル（既存のスタイルをmain-title2に変更） */
    .main-title2 { 
        font-size: 2.2rem !important; 
        font-weight: 900 !important; 
        text-align: center; 
        color: #ffff00; 
        text-shadow: 3px 3px 0px #ff0000; 
        margin-bottom: 0.2rem; 
        letter-spacing: 2px;
    } 

    /* 「終了画面ガチャ」の点滅 */
    .main-title3 {
        animation: blink 0.5s infinite alternate;
    }
    
    /* 激しいグラデーションと立体文字のタイトル */
    .main-title2 { 
        font-size: 2.5rem !important; 
        font-weight: 900 !important; 
        text-align: center; 
        color: #ffff00; /* 黄色テキスト */
        text-shadow: 3px 3px 0px #ff0000; /* 赤い影 */
        margin-bottom: 0.2rem; 
        letter-spacing: 2px;
    } 

    .main-title3{
        animation: blink 0.5s infinite alternate;
    }
    
    .sub-title { 
        text-align: center; 
        color: #00ff00; /* ライムグリーン */
        font-size: 0.9rem; 
        font-weight: bold;
        margin-bottom: 1.5rem; 
    } 
    
    /* キリ番・アクセスカウンター風 */
    .counter-box {
        text-align: center;
        font-size: 0.9rem;
        color: #ffffff;
        margin-bottom: 2rem;
    }
    .counter-num {
        background-color: #000000;
        color: #ff0000;
        font-family: 'Courier New', monospace;
        padding: 2px 6px;
        border: 1px solid #ffffff;
        font-weight: bold;
    }

    /* 2000年代特有の「立体枠線テーブル」風ボックス */
    .question-box { 
        background-color: #c0c0c0; /* Windows 95/98風グレー */
        color: #000000;
        padding: 1.5rem; 
        border-top: 3px solid #ffffff;
        border-left: 3px solid #ffffff;
        border-right: 3px solid #808080;
        border-bottom: 3px solid #808080;
        margin-bottom: 1.5rem; 
    } 
    
    .question-box h3 {
        color: #000080 !important;
        font-size: 1.2rem !important;
        font-weight: bold !important;
        margin-top: 0px !important;
    }

    /* 当時流行したキリ番御礼メッセージ風の結果表示 */
    .result-text { 
        font-size: 2.2rem !important; 
        font-weight: 900 !important; 
        text-align: center; 
        color: #ff00ff; /* マゼンタ */
        background-color: #00ffff; /* シアン背景 */
        border: 4px dashed #ff0000;
        padding: 1rem 0; 
        margin-top: 1rem;
        animation: blink 0.8s infinite alternate; /* 点滅 */
    } 

    /* 伝説のキリ番点滅アニメーション */
    @keyframes blink {
        0% { opacity: 1.0; }
        100% { opacity: 0.2; }
    }

    /* 注意書き・考察部分のレトロ化 */
    .retro-notice {
        background-color: #000000;
        border: 1px solid #00ff00;
        color: #00ff00;
        padding: 10px;
        font-size: 0.9rem;
        font-family: monospace;
    }
</style> 
""", unsafe_allow_html=True) 

# タイトル表示 
st.markdown('<p class="main-title"><span><span>オモコロチャンネル オモコロチャンネル&nbsp;&nbsp;&nbsp;&nbsp;</span><span>オモコロチャンネル オモコロチャンネル&nbsp;&nbsp;&nbsp;&nbsp;</span><span>オモコロチャンネル オモコロチャンネル&nbsp;&nbsp;&nbsp;&nbsp;</span></span></p>', unsafe_allow_html=True)
st.markdown('<p class="main-title2">━━🎰 <span class="main-title3">終了画面ガチャ</span> 🎰━━</p>', unsafe_allow_html=True) 
st.markdown('<p class="sub-title">～オモコロチャンネルの軌跡（2025.05.02-2026.04.29版）～</p>', unsafe_allow_html=True) 

# アクセスカウンター（雰囲気演出用のダミー）
st.markdown('<div class="counter-box">あなたは <span class="counter-num">0007558</span> 人目の旅人です（キリ番報告はBBSまで）</div>', unsafe_allow_html=True)
st.markdown('<center><font size="2" color="#ff0000">※IE6.0以外では正しく表示されない場合があります</font></center><br>', unsafe_allow_html=True)

# --- セッション状態（記憶）の初期化 --- 
if "step" not in st.session_state: 
    st.session_state.step = 1 
if "has_main" not in st.session_state: 
    st.session_state.has_main = None 
if "main_person" not in st.session_state: 
    st.session_state.main_person = "なし" 
if "video_type" not in st.session_state: 
    st.session_state.video_type = None 
if "has_absent" not in st.session_state: 
    st.session_state.has_absent = None 
if "absent_person" not in st.session_state: 
    st.session_state.absent_person = "なし" 
if "winner_person" not in st.session_state: 
    st.session_state.winner_person = "なし" 

# 最初からやり直すボタン 
if st.session_state.step > 1: 
    if st.button("📱 ＴＯＰに戻る（リセット）", type="secondary"): 
        for key in st.session_state.keys(): 
            del st.session_state[key] 
        st.rerun() 

# --- 各ステップの一問一答処理 --- 

# 【Q1. 主演者の有無】 
if st.session_state.step == 1: 
    with st.container(): 
        st.markdown('<div class="question-box">', unsafe_allow_html=True) 
        st.markdown("### 質問その１：動画に明確な「主演者（主役）」はいますか？") 
        has_main = st.radio("", ["なし", "あり"], horizontal=True, label_visibility="collapsed") 
        st.markdown('</div>', unsafe_allow_html=True) 
         
        if st.button("次へ進む ＞＞", use_container_width=True): 
            st.session_state.has_main = has_main 
            st.session_state.step = 1.5 if has_main == "あり" else 2 
            st.rerun() 

# 【Q1-Sub. 主演者の選択】 
elif st.session_state.step == 1.5: 
    with st.container(): 
        st.markdown('<div class="question-box">', unsafe_allow_html=True) 
        st.markdown("### 質問その１（追記）：主演者は誰ですか？") 
        main_person = st.selectbox("", ["永田", "原宿", "加藤", "ARuFa", "恐山"], label_visibility="collapsed") 
        st.markdown('</div>', unsafe_allow_html=True) 
         
        if st.button("運命を確定する ＞＞", use_container_width=True): 
            st.session_state.main_person = main_person 
            st.session_state.step = 5 
            st.rerun() 

# 【Q2. 動画の形式】 
elif st.session_state.step == 2: 
    with st.container(): 
        st.markdown('<div class="question-box">', unsafe_allow_html=True) 
        st.markdown("### 質問その２：動画の形式はどちらですか？") 
        video_type = st.radio("", ["非対戦形式", "対戦形式（対決・クイズ・ゲームなど）"], horizontal=True, label_visibility="collapsed") 
        st.markdown('</div>', unsafe_allow_html=True) 
         
        if st.button("次へ進む ＞＞", use_container_width=True): 
            st.session_state.video_type = video_type 
            st.session_state.step = 3 
            st.rerun() 

# 【Q3. 不在者の有無】 
elif st.session_state.step == 3: 
    with st.container(): 
        st.markdown('<div class="question-box">', unsafe_allow_html=True) 
        st.markdown("### 質問その３：動画を欠席しているメンバー（不在者）はいますか？") 
        has_absent = st.radio("", ["なし", "あり"], horizontal=True, label_visibility="collapsed") 
        st.markdown('</div>', unsafe_allow_html=True) 
         
        if st.button("次へ進む ＞＞", use_container_width=True): 
            st.session_state.has_absent = has_absent 
            if has_absent == "あり": 
                st.session_state.step = 3.5 
            elif st.session_state.video_type == "対戦形式（対決・クイズ・ゲームなど）": 
                st.session_state.step = 4 
            else: 
                st.session_state.step = 5 
            st.rerun() 

# 【Q3-Sub. 不在者の選択】 
elif st.session_state.step == 3.5: 
    with st.container(): 
        st.markdown('<div class="question-box">', unsafe_allow_html=True) 
        st.markdown("### 質問その３（追記）：不在者は誰ですか？") 
        absent_person = st.selectbox("", ["永田", "原宿", "加藤", "ARuFa", "恐山"], label_visibility="collapsed") 
        st.markdown('</div>', unsafe_allow_html=True) 
         
        if st.button("運命を確定する ＞＞", use_container_width=True): 
            st.session_state.absent_person = absent_person 
            if st.session_state.video_type == "対戦形式（対決・クイズ・ゲームなど）": 
                st.session_state.step = 4 
            else: 
                st.session_state.step = 5 
            st.rerun() 

# 【Q4. 優勝者の選択】 
elif st.session_state.step == 4: 
    with st.container(): 
        st.markdown('<div class="question-box">', unsafe_allow_html=True) 
        st.markdown("### 質問その４：優勝者は誰ですか？") 
        winner_person = st.selectbox("", ["なし", "永田", "原宿", "加藤", "ARuFa", "恐山"], label_visibility="collapsed") 
        st.markdown('</div>', unsafe_allow_html=True) 
         
        if st.button("運命を確定する ＞＞", use_container_width=True): 
            st.session_state.winner_person = winner_person 
            st.session_state.step = 5 
            st.rerun() 

# --- 【ステップ5: ガチャ画面】 --- 
elif st.session_state.step == 5: 
    has_main = st.session_state.has_main 
    main_person = st.session_state.main_person 
    video_type = st.session_state.video_type 
    has_absent = st.session_state.has_absent 
    absent_person = st.session_state.absent_person 
    winner_person = st.session_state.winner_person 

    prediction = {} 

    def add_blank_distribution(target_dict, total_pct, distribution): 
        for item, item_ratio in distribution.items(): 
            target_dict[item] = target_dict.get(item, 0.0) + (total_pct * (item_ratio / 100.0)) 

    # 1. 主演エンド 
    if has_main == "あり": 
        if main_person == "永田": prediction = {"永田ガチャ": 100.0} 
        elif main_person == "原宿": prediction = {"あったけぇ金": 100.0} 
        elif main_person == "加藤": prediction = {"電脳チャイナパトロール": 100.0} 
        elif main_person == "ARuFa": prediction = {"プライドの高いおじさん": 100.0} 
        elif main_person == "恐山": prediction = {"なにがあるのうた": 100.0} 

    # 2. 対戦形式かつ不在者なし 
    elif video_type == "対戦形式（対決・クイズ・ゲームなど）" and has_absent == "なし": 
        blank_dist = {"ふとやるコーナー": 40, "なにがあるのうた": 25, "石モッパン": 10, "ピタゴラ": 5, "低評価博士": 5, "永田ガチャ": 5, "キュートペット永田くん": 5, "電脳チャイナパトロール": 5} 
         
        if winner_person != "なし": 
            p_route = 36.46 
            if winner_person == "永田": 
                p_label = 28.0 
                prediction["永田ガチャ"] = p_route * (p_label / 100.0) * 0.1429 
                prediction["低評価博士"] = p_route * (p_label / 100.0) * 0.4286 
                prediction["高評価博士"] = p_route * (p_label / 100.0) * 0.1429 
                prediction["チャンネル登録体操"] = p_route * (p_label / 100.0) * 0.2857 
            elif winner_person == "原宿": 
                p_label = 50.0 
                prediction["しょん蛸別館"] = p_route * (p_label / 100.0) * 0.75 
                prediction["石モッパン"] = p_route * (p_label / 100.0) * 0.25 
            elif winner_person == "加藤": 
                p_label = 42.31 
                prediction["電脳チャイナパトロール"] = p_route * (p_label / 100.0) * 1.0 
            elif winner_person == "ARuFa": 
                p_label = 42.11 
                prediction["プライドの高いおじさん"] = p_route * (p_label / 100.0) * 1.0 
            elif winner_person == "恐山": 
                p_label = 35.0 
                prediction["なにがあるのうた"] = p_route * (p_label / 100.0) * 0.5714 
                prediction["ピタゴラ"] = p_route * (p_label / 100.0) * 0.1429 
             
            p_remain = p_route * ((100.0 - p_label) / 100.0) 
            ratio_sum = 20.83 + 28.13 
            p_remain_blank = p_remain * (20.83 / ratio_sum) 
            p_remain_special = p_remain * (28.13 / ratio_sum) 
             
            add_blank_distribution(prediction, p_remain_blank, blank_dist) 
            prediction["特殊（画面なし）"] = prediction.get("特殊（画面なし）", 0.0) + p_remain_special 
             
            add_blank_distribution(prediction, 20.83 * (100 - p_route)/100, blank_dist) 
            prediction["特殊（画面なし）"] = prediction.get("特殊（画面なし）", 0.0) + (28.13 * (100 - p_route)/100) 
        else: 
            add_blank_distribution(prediction, 20.83 + 15.63, blank_dist) 
            prediction["特殊（画面なし）"] = 28.13 + 35.41 

    # 3. 対戦形式かつ不在あり 
    elif video_type == "対戦形式（対決・クイズ・ゲームなど）" and has_absent == "あり": 
        p_winner_route = 17.86 
        p_absent_route = 67.86 
         
        if winner_person == "永田": 
            prediction["永田ガチャ"] = prediction.get("永田ガチャ", 0.0) + (p_winner_route * 0.3333 * 0.50) 
            prediction["低評価博士"] = prediction.get("低評価博士", 0.0) + (p_winner_route * 0.3333 * 0.25) 
            prediction["チャンネル登録体操"] = prediction.get("チャンネル登録体操", 0.0) + (p_winner_route * 0.3333 * 0.25) 
        elif winner_person == "原宿": 
            prediction["しょん蛸別館"] = prediction.get("しょん蛸別館", 0.0) + (p_winner_route * 0.90 * 0.50) 
            prediction["石モッパン"] = prediction.get("石モッパン", 0.0) + (p_winner_route * 0.90 * 0.50) 
        elif winner_person == "恐山": 
            prediction["ピタゴラ"] = prediction.get("ピタゴラ", 0.0) + (p_winner_route * 0.25 * 0.50) 
            prediction["なにがあるのうた"] = prediction.get("なにがあるのうた", 0.0) + (p_winner_route * 0.25 * 0.50) 
             
        if absent_person == "永田": 
            prediction["永田ガチャ"] = prediction.get("永田ガチャ", 0.0) + (p_absent_route * 0.50 * 0.80) 
            prediction["キュートペット永田くん"] = prediction.get("キュートペット永田くん", 0.0) + (p_absent_route * 0.50 * 0.20) 
        elif absent_person == "原宿": 
            prediction["しょん蛸別館"] = prediction.get("しょん蛸別館", 0.0) + (p_absent_route * 0.90 * 0.63) 
            prediction["あったけぇ金"] = prediction.get("あったけぇ金", 0.0) + (p_absent_route * 0.90 * 0.25) 
            prediction["石モッパン"] = prediction.get("石モッパン", 0.0) + (p_absent_route * 0.90 * 0.12) 
        elif absent_person == "加藤": 
            prediction["電脳チャイナパトロール"] = prediction.get("電脳チャイナパトロール", 0.0) + (p_absent_route * 0.50 * 1.0) 
        elif absent_person == "ARuFa": 
            prediction["プライドの高いおじさん"] = prediction.get("プライドの高いおじさん", 0.0) + (p_absent_route * 0.5714 * 1.0) 
        elif absent_person == "恐山": 
            prediction["なにがあるのうた"] = prediction.get("なにがあるのうた", 0.0) + (p_absent_route * 1.0 * 0.80) 
            prediction["不快"] = prediction.get("不快", 0.0) + (p_absent_route * 1.0 * 0.20) 

        prediction["ふとやるコーナー"] = prediction.get("ふとやるコーナー", 0.0) + 3.57 + (p_winner_route * 0.2) 
        prediction["特殊（画面なし）"] = prediction.get("特殊（画面なし）", 0.0) + 3.57 + (p_absent_route * 0.1) 

    # 4. 非対戦形式かつ不在者あり 
    elif video_type == "非対戦形式" and has_absent == "あり": 
        p_absent_route = 62.50 
        if absent_person == "永田": 
            prediction["永田ガチャ"] = p_absent_route * 0.80 
            prediction["キュートペット永田くん"] = p_absent_route * 0.20 
        elif absent_person == "原宿": 
            prediction["あったけぇ金"] = p_absent_route * 0.40 * 0.50 
            prediction["石モッパン"] = p_absent_route * 0.40 * 0.50 
            add_blank_distribution(prediction, p_absent_route * 0.60 * 0.66, {"なにがあるのうた": 70, "チャンネル登録体操": 30}) 
            prediction["特殊（画面なし）"] = p_absent_route * 0.60 * 0.34 
        elif absent_person == "加藤": 
            prediction["電脳チャイナパトロール"] = p_absent_route * 1.0 
        elif absent_person == "ARuFa": 
            prediction["プライドの高いおじさん"] = p_absent_route * 0.6667 
            add_blank_distribution(prediction, p_absent_route * 0.3333 * 0.66, {"なにがあるのうた": 70, "チャンネル登録体操": 30}) 
            prediction["特殊（画面なし）"] = p_absent_route * 0.3333 * 0.34 
        elif absent_person == "恐山": 
            prediction["なにがあるのうた"] = p_absent_route * 1.0 
             
        add_blank_distribution(prediction, 25.0, {"なにがあるのうた": 70, "チャンネル登録体操": 30}) 
        prediction["特殊（画面なし）"] = prediction.get("特殊（画面なし）", 0.0) + 12.50 

    # 5. 非対戦かつ不在者なし 
    else: 
        blank_dist_non_combat = {"なにがあるのうた": 37.50, "ふとやるコーナー": 22.22, "石モッパン": 6.94, "あったけぇ金": 5.56, "高評価博士": 5.56, "電脳チャイナパトロール": 5.56, "ピタゴラ": 4.17, "キュートペット永田くん": 2.78, "不快": 2.78} 
        add_blank_distribution(prediction, 63.72, blank_dist_non_combat) 
        prediction["特殊（画面なし）"] = 100.0 - sum(prediction.values()) 

    # --- 画面描画 --- 
    with st.container(): 
        st.markdown('<div class="question-box" style="text-align: center;">', unsafe_allow_html=True) 
        st.markdown("### 💾 データ解析が完了しました") 
        st.write("蓄積されたデータモデルに基づき、脳内シミュレートを実行します。") 
        st.markdown('</div>', unsafe_allow_html=True) 

    # ガチャを引くボタン（当時の「送信」ボタン風）
    if st.button("🔮 ガチャを引く（運命の決定）", type="primary", use_container_width=True): 
        total_w = sum(prediction.values()) 
        candidates = list(prediction.keys()) 
        weights = [w / total_w for w in prediction.values()] 
         
        result_ending = random.choices(candidates, weights=weights, k=1)[0] 
         
        st.balloons() 
        st.markdown("<p class='result-text'>💥 " + result_ending + " 💥</p>", unsafe_allow_html=True) 
         
        # 考察部分（テキストサイトの管理人コメント風）
        st.write("---")
        st.markdown("### ✒ 管理人からのコメント") 
        if "特殊" in result_ending: 
            st.markdown('<div class="retro-notice">【警告】このデータパターンだと画面が出ずに終わる「特殊エンド」の可能性が濃厚のようです。。</div>', unsafe_allow_html=True) 
        elif "なにがあるのうた" in result_ending or "ふとやるコーナー" in result_ending: 
            st.markdown(f'<div class="retro-notice">やはり定番の『{result_ending}』が出ましたね（笑）これぞ王道って感じです！！キリ番おめでとう！</div>', unsafe_allow_html=True) 
        else: 
            st.markdown(f'<div class="retro-notice">お見事！！確率の壁を越えて固有ラベル『{result_ending}』がヒットしました！！カキコお待ちしてます！</div>', unsafe_allow_html=True)
