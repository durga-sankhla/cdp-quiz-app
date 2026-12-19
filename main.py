questions = [
    {
        "question": "पियाजे के अनुसार 'मूर्त संक्रियात्मक अवस्था' किस आयु में होती है?",
        "options": ["A. 0–2 वर्ष", "B. 2–7 वर्ष", "C. 7–11 वर्ष", "D. 11 वर्ष के बाद"],
        "answer": "C"
    },
    {
        "question": "‘निकटस्थ विकास क्षेत्र’ (ZPD) की अवधारणा किसने दी?",
        "options": ["A. जीन पियाजे", "B. लेव वाइगोत्स्की", "C. बी. एफ. स्किनर", "D. जॉन वॉटसन"],
        "answer": "B"
    },
    {
        "question": "प्रयास और भूल (Trial and Error) द्वारा सीखने का सिद्धांत किसने दिया?",
        "options": ["A. एडवर्ड थॉर्नडाइक", "B. इवान पावलॉव", "C. कोहलर", "D. बंडूरा"],
        "answer": "A"
    },
    {
        "question": "बहु-बुद्धि का सिद्धांत किस मनोवैज्ञानिक ने दिया?",
        "options": ["A. हॉवर्ड गार्डनर", "B. अल्बर्ट बंडूरा", "C. जीन पियाजे", "D. अब्राहम मैस्लो"],
        "answer": "A"
    },
    {
        "question": "समावेशी शिक्षा का मुख्य उद्देश्य क्या है?",
        "options": [
            "A. केवल प्रतिभाशाली बच्चों को पढ़ाना",
            "B. सभी बच्चों को साथ सीखने के अवसर देना",
            "C. बच्चों को अलग-अलग करना",
            "D. केवल परीक्षा के अंकों पर ध्यान देना"
        ],
        "answer": "B"
    }
]


def start_quiz():
    score = 0
    print("CTET/REET Psychology Quiz")
    print("-" * 30)

    for number, item in enumerate(questions, start=1):
        print(f"\nप्रश्न {number}: {item['question']}")

        for option in item["options"]:
            print(option)

        user_answer = input("अपना उत्तर (A/B/C/D) लिखें: ").strip().upper()

        if user_answer == item["answer"]:
            print("सही उत्तर!")
            score += 1
        else:
            print(f"गलत। सही उत्तर: {item['answer']}")

    print(f"\nआपका स्कोर: {score}/{len(questions)}")


if __name__ == "__main__":
    start_quiz()
