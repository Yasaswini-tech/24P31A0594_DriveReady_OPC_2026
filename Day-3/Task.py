

def is_available(item: str) -> bool:
    """Check whether a service is listed in the catalogue, not actual availability."""
    return item.strip().lower() in SERVICES


def make_chain(system: str, temperature: float = 0.3):
    llm = ChatGroq(model=MODEL, temperature=temperature, timeout=30, max_retries=1)
    prompt = ChatPromptTemplate.from_messages([
        ('system', system), MessagesPlaceholder('history'), ('human', '{question}')
    ])
    return prompt | llm | StrOutputParser()


def chat(system: str) -> None:
    chain = make_chain(system)
    history = []
    print('Type /reset to clear memory or exit to return.')
    while True:
        question = input('Customer: ').strip()
        if question.lower() == 'exit':
            return
        if question == '/reset':
            history.clear()
            print('Memory cleared.')
            continue
        if not question:
            continue
        try:
            answer = chain.invoke({'history': history, 'question': question})
            history.extend([('human', question), ('ai', answer)])
            history = history[-8:]
            print('Assistant:', answer)
        except Exception as exc:
            print('Request failed:', type(exc).__name__)


def run_tests(system: str, filename: str, temperature: float = 0.3) -> tuple:
    chain = make_chain(system, temperature)
    with (BASE / filename).open(encoding='utf-8', newline='') as file:
        rows = list(csv.DictReader(file))
    passed = errors = 0
    outcomes = []
    for row in rows:
        try:
            answer = chain.invoke({'history': [], 'question': row['question']})
            ok = row['must_include'].casefold() in answer.casefold()
            passed += int(ok)
            outcomes.append('PASS' if ok else 'FAIL')
            print(outcomes[-1], '|', row['question'], '|', answer)
        except Exception as exc:
            errors += 1
            outcomes.append('ERROR')
            print('ERROR |', row['question'], '|', type(exc).__name__)
    total = len(rows)
    print(f'{passed}/{total} passed ({passed / total:.0%})' if total else 'No tests found')
    print('API errors:', errors)
    return passed, total, errors, outcomes


def experiments() -> None:
    results = {}
    for label, system, temp in [('Baseline', PIXEL, 0.3), ('Improved', IMPROVED, 0.3),
                                ('High temperature 1', IMPROVED, 1.0),
                                ('High temperature 2', IMPROVED, 1.0)]:
        print('\n---', label, '---')
        results[label] = run_tests(system, 'tests.csv', temp)
    print('\nSummary:')
    for label, (passed, total, errors, _) in results.items():
        print(f'{label}: {passed}/{total}; errors={errors}')
    if not any(result[2] for result in results.values()):
        print('Improvement in passed tests:', results['Improved'][0] - results['Baseline'][0])
        print('High temperature outcomes changed:', results['High temperature 1'][3] != results['High temperature 2'][3])
    else:
        print('Resolve API errors before comparing results.')


def agent_demo() -> None:
    llm = ChatGroq(model=MODEL, temperature=0.3, timeout=30)
    agent = create_agent(model=llm, tools=[], system_prompt=BAKERY)
    result = agent.invoke({'messages': [{'role': 'user', 'content': 'Do you make eggless cakes?'}]})
    print(result['messages'][-1].content)


def main() -> None:
    key = os.getenv('GROQ_API_KEY', '').strip()
    if not key:
        print('Please configure your GROQ_API_KEY.')
        return
    os.environ['GROQ_API_KEY'] = key
    while True:
        print('\n========== DRIVE READY | DAY 3 ==========')
        print('1. Bakery chatbot\n2. Bakery tests\n3. Pixel Studio chatbot\n4. Prompt and temperature experiments\n5. LangChain agent preview\n6. Day-4 function demo\n7. Exit')
        choice = input('Choose: ').strip()
        try:
            if choice == '1': chat(BAKERY)
            elif choice == '2': run_tests(BAKERY, 'bakery_tests.csv')
            elif choice == '3': chat(IMPROVED)
            elif choice == '4': experiments()
            elif choice == '5': agent_demo()
            elif choice == '6':
                print('Two posters: Rs', get_price('poster design', 2))
                print('Logo design listed:', is_available('logo design'))
                print('Video editing listed:', is_available('video editing'))
            elif choice == '7': break
            else: print('Invalid choice.')
        except Exception as exc:
            print('Operation failed:', type(exc).__name__)


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print('\nGoodbye!')
