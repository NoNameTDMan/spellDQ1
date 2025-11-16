import streamlit as st
import unicodedata
import random as rd




st.title("DQ1 ふっかつのじゅもんメーカー")



#名前一文字を6bitの2進数にして返す関数
def nameToBinary(char):
  key = [k for k, v in nameDict.items() if v == char][0]
  return format(key, "06b")

#名前に使われる文字と番号との関係
nameDict = {0:"０", 1:"１", 2:"２", 3:"３", 4:"４", 5:"５", 6:"６", 7:"７", 8:"８", 9:"９",
            10:"あ", 11:"い", 12:"う", 13:"え", 14:"お", 15:"か", 16:"き", 17:"く", 18:"け", 19:"こ",
            20:"さ", 21:"し", 22:"す", 23:"せ", 24:"そ", 25:"た", 26:"ち", 27:"つ", 28:"て", 29:"と",
            30:"な", 31:"に", 32:"ぬ", 33:"ね", 34:"の", 35:"は", 36:"ひ", 37:"ふ", 38:"へ", 39:"ほ",
            40:"ま", 41:"み", 42:"む", 43:"め", 44:"も", 45:"や", 46:"ゆ", 47:"よ", 48:"ら", 49:"り",
            50:"る", 51:"れ", 52:"ろ", 53:"わ", 54:"を", 55:"ん", 56:"っ", 57:"ゃ", 58:"ゅ", 59:"ょ",
            60:"゛", 61:"゜", 62:"ー", 63:"　"}

#ふっかつのじゅもんに使われる文字と番号との関係
passDict = {0:"あ", 1:"い", 2:"う", 3:"え", 4:"お", 5:"か", 6:"き", 7:"く", 8:"け", 9:"こ",
            10:"さ", 11:"し", 12:"す", 13:"せ", 14:"そ", 15:"た", 16:"ち", 17:"つ", 18:"て", 19:"と",
            20:"な", 21:"に", 22:"ぬ", 23:"ね", 24:"の", 25:"は", 26:"ひ", 27:"ふ", 28:"へ", 29:"ほ",
            30:"ま", 31:"み", 32:"む", 33:"め", 34:"も", 35:"や", 36:"ゆ", 37:"よ", 38:"ら", 39:"り",
            40:"る", 41:"れ", 42:"ろ", 43:"わ", 44:"が", 45:"ぎ", 46:"ぐ", 47:"げ", 48:"ご", 49:"ざ",
            50:"じ", 51:"ず", 52:"ぜ", 53:"ぞ", 54:"だ", 55:"ぢ", 56:"づ", 57:"で", 58:"ど", 59:"ば",
            60:"び", 61:"ぶ", 62:"べ", 63:"ぼ"}

weapon_list = ["なし", "たけざお", "こんぼう", "どうのつるぎ", "てつのおの", "はがねのつるぎ", "ほのおのつるぎ", "ロトのつるぎ"]
armor_list = ["なし", "ぬののふく", "かわのふく", "くさりかたびら", "てつのよろい", "はがねのよろい", "まほうのよろい", "ロトのよろい"]
shield_list = ["なし", "かわのたて", "てつのたて", "みかがみのたて"]
uroko_list = ["そうびしていない", "そうびした"]
yubiwa_list = ["そうびしていない", "そうびした"]
kubikazari_list = ["もっていない", "もっている"]
dragon_list = ["たおしていない", "たおした"]
golem_list = ["たおしていない", "たおした"]
item_list = ["なし", "たいまつ", "せいすい", "キメラのつばさ", "りゅうのうろこ", "ようせいのふえ", "せんしのゆびわ", "ロトのしるし", "おうじょのあい", "のろいのベルト", "ぎんのたてごと", "しのくびかざり", "たいようのいし", "あまぐものつえ", "にじのしずく"]

switch = st.radio("＊「おお　ゆうしゃよ！  \n　　よくぞ　もどってきてくれた！」", ["じゅもんを　つくる！", "ふっかつする！"])

if switch == "じゅもんを　つくる！":
    st.subheader("ステータス")
    col1_1, col1_2, col1_3= st.columns(3)
    with col1_1:
        name = st.text_input("なまえ", placeholder="ゆうしや")
    with col1_2:
        exp = st.number_input("けいけんち", 0)
    with col1_3:
        gold = st.number_input("ゴールド", 0)

    st.subheader("そうび")
    col2_1, col2_2 = st.columns(2)
    with col2_1:
        weapon = st.selectbox("ぶき", weapon_list)
        armor = st.selectbox("よろい", armor_list)
        sheild = st.selectbox("たて", shield_list)

    with col2_2:
        uroko = st.selectbox("りゅうのうろこ", uroko_list)
        yubiwa = st.selectbox("せんしのゆびわ", yubiwa_list)
        kubikazari = st.selectbox("しのくびかざり", kubikazari_list)

    st.subheader("どうぐ")
    col3_1, col3_2 = st.columns(2)
    with col3_1:
        item1 = st.selectbox("どうぐ1", item_list)
        item2 = st.selectbox("どうぐ2", item_list)
        item3 = st.selectbox("どうぐ3", item_list)
        item4 = st.selectbox("どうぐ4", item_list)
    with col3_2:
        item5 = st.selectbox("どうぐ5", item_list)
        item6 = st.selectbox("どうぐ6", item_list)
        item7 = st.selectbox("どうぐ7", item_list)
        item8 = st.selectbox("どうぐ8", item_list)
    col4_1, col4_2 = st.columns(2)
    with col4_1:
        yakusou = st.selectbox("やくそう", [0, 1, 2, 3, 4, 5, 6])
    with col4_2:
        kagi = st.selectbox("かぎ", [0, 1, 2, 3, 4, 5, 6])

    item = [item1, item2, item3, item4, item5, item6, item7, item8]

    st.subheader("たおしたボス")
    col5_1, col5_2 = st.columns(2)
    with col5_1:
        dragon = st.selectbox("ドラゴン", dragon_list)
    with col5_2:
        golem = st.selectbox("ゴーレム", golem_list)

    st.subheader("パターン")
    switch_p = st.radio("", ["ランダム", "してい"])
    if switch_p == "ランダム":
        pattern = 0
    elif switch_p == "してい":
        pattern = st.selectbox("パターン", [0, 1, 2, 3, 4, 5, 6, 7])

    #name = "４ひえた"
    #exp = 2898
    #gold = 15143
    #weapon = "こんぼう"
    #armor = "くさりかたびら"
    #sheild = "なし"
    #yakusou = 4
    #kagi = 1
    #item = ["なし", "ようせいのふえ", "ロトのしるし", "のろいのベルト", "せいすい", "ぎんのたてごと", "たいようのいし", "ようせいのふえ"]
    #uroko = 1
    ##yubiwa = 1
    #kubikazari = 0
    #dragon = 0
    #golem = 1
    current_pattern = 0
    check = 0

    if st.button("じゅもんをきく！"):
        error_flag = 0
        if name == "":
            st.error("なまえがにゅうりょくされていません！")
            exit()
        errorname = list(name)
        for i in errorname:
            if unicodedata.east_asian_width(i) == 'Na':
                st.error("なまえに半角英数がふくまれています！")
                error_flag = 1
                exit()
        weapon = weapon_list.index(weapon)
        armor = armor_list.index(armor)
        sheild = shield_list.index(sheild)
        uroko = uroko_list.index(uroko)
        yubiwa = yubiwa_list.index(yubiwa)
        kubikazari = kubikazari_list.index(kubikazari)
        dragon = dragon_list.index(dragon)
        golem = golem_list.index(golem)
        item = [item_list.index(i) for i in item]
        if switch_p == "ランダム":
            while(pattern == current_pattern):
                pattern = rd.randint(0, 7)
            current_pattern = pattern

        HXname = [nameToBinary(char) for char in name]
        HXexp = format(exp, "016b")
        HXgold = format(gold, "016b")

        HXweapon = format(weapon, "03b")
        HXarmor = format(armor, "03b")
        HXsheild = format(sheild, "02b")
        HXuroko = format(uroko, "01b")
        HXyubiwa = format(yubiwa, "01b")
        HXkubikazari = format(kubikazari, "01b")

        HXitem = [format(i, "04b") for i in item]
        HXyakusou = format(yakusou, "04b")
        HXkagi = format(kagi, "04b")

        HXdragon = format(dragon, "01b")
        HXgolem = format(golem, "01b")

        HXpattern = format(pattern, "03b")
        HXcheck = format(check, "08b")

        bytes = [    "00000000" ,
                    HXexp[8:],
                    HXpattern[2]   + HXkubikazari    + HXname[2],

                    HXitem[3]      + HXitem[2],
                    HXgold[8:],
                    HXname[0]      + HXgolem       + HXpattern[1],

                    HXitem[7]      + HXitem[6],
                    HXpattern[0]   + HXdragon      + HXname[3],
                    HXweapon       + HXarmor       + HXsheild,

                    HXgold[:8],
                    HXkagi         + HXyakusou,
                    HXitem[5]      + HXitem[4],

                    HXexp[:8],
                    HXuroko        + HXname[1]     + HXyubiwa,
                    HXitem[1]      + HXitem[0]
                ]

        print(bytes)
            
        # CRCを計算する
        def calculateCRC():
            crc = 0
            for i in range(14):
                octed = bytes[i+1]

                octed = int(octed, 2)  # 抜き出した2進数（文字列）を10進数の数値型に変換

                for j in range(8):
                    if((((crc >> 8) ^ octed) & 0x80) != 0):
                        carryBit = True
                    else:
                        carryBit = False

                    crc = (crc << 1) & 0xffff
                    octed = (octed << 1) & 0xff
                    if(carryBit):
                        crc ^= 0x1021

                    #print("j="+str(j)+" "+str(i*8+(j+1)))
                    #print("carryBit="+str(carryBit))
                    #print("crc="+ format(crc, "016b"))
                    #print("octed="+str(octed))
            return format(crc & 0xff, "08b")

        crc = calculateCRC()
        bytes[0] = crc

        print(crc)

        # バイト単位データを、文字単位に変換（6bit）
        password = ""
        for i in range(0, 15, 3):
            bit24 = (int(bytes[i + 2], 2) << 16) | (int(bytes[i + 1], 2) << 8) | (int(bytes[i], 2))
            bit24_str = format(bit24, "024b")
            password += bit24_str[18:] + bit24_str[12:18] + bit24_str[6:12] + bit24_str[:6]

        print(password)

        #4とひとつ前のコードを足していく
        password2 = ""
        passTemp = list(password)
        prev = 0
        prevChar = ""

        for i in range(20):
            char = ""
            for j in range(6):
                char += passTemp.pop(0)

            prev = (int(char, 2) + prev + 4) & 0x3f
            prevChar = format(prev, "06b")

            password2 += prevChar
            print(prevChar)

        print(password2)

        # 復活の呪文に変換し表示する
        jumon = ""
        passTemp = list(password2) # パスワードをリスト化する

        for i in range(20):

            char = ""
            for j in range(6):
                char += passTemp.pop(0) # パスワードの6bit分をcharに格納

            # 6bit分の2進数を文字にして復活の呪文に追加
            jumon += passDict[int(char, 2)]

        print(jumon)
        jumon = list(jumon)
        jumon1 = ""
        jumon2 = ""
        jumon3 = ""
        for i in range(0, 5):
            jumon1 += jumon[i]
        for i in range(5, 12):
            jumon2 += jumon[i]
        jumon2 += "  \n"
        for i in range(12, 17):
            jumon2 += jumon[i]
        for i in range(17, 20):
            jumon3 += jumon[i]
        
        jumon = "　".join([jumon1, jumon2, jumon3])
        
        #for i in range(20):
        #    spell += jumon[i]
        #    if i == 5 | i == 17:
        #        spell += " "
        #   if i == 11:
        #        spell += "  \n"
        #jumon = ''.join(spell)
            
            
        st.write("＊「そなたに　ふっかつの　じゅもんを  \n　　おしえよう！」")
        st.write(jumon)
        st.write("＊「 これを　かきとめておくのだぞ。」")
    
elif switch == "ふっかつする！":
    jumon = st.text_input("ふっかつのじゅもんを　いれてください", placeholder="＊＊＊＊＊　＊＊＊＊＊＊＊　＊＊＊＊＊　＊＊＊")
    