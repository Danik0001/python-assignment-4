from analytics import FileManager, DataLoader, GpaAnalyser, CountryAnalyser, ResultSaver, Report


def main():
    filename = "students.csv"

    file_manager = FileManager(filename)

    if not file_manager.check_file():
        return

    file_manager.create_output_folder()

    data_loader = DataLoader(filename)
    data_loader.load()
    data_loader.preview()

    print("\n" + "-" * 30)
    print("Running all analysers:")
    print("-" * 30)

    analysers = [
        GpaAnalyser(data_loader.students),
        CountryAnalyser(data_loader.students)
    ]

    for analyser in analysers:
        print(analyser)
        analyser.analyse()
        analyser.print_results()

    print("\n" + "-" * 30)
    print("Generating final report:")
    print("-" * 30)

    main_analyser = GpaAnalyser(data_loader.students)
    saver = ResultSaver(main_analyser.result, "output/result.json")
    report = Report(main_analyser, saver)
    report.generate()


if __name__ == "__main__":
    main()
