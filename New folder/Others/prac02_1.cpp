#include <iostream>
#include <vector>
#include <algorithm> // Required for ranges::sort, ranges::minmax
#include <numeric>   // Required for reduce
#include <print>     // C++23 feature for clean formatting

int main() {
    std::vector<double> scores;

    while (true) {
        std::print("Enter student score (or -1 to finish): ");
        double score;
        
        // 1. Handle invalid inputs (like text) or stream failures
        if (!(std::cin >> score)) {
            std::println("⚠️ Invalid input! Please enter a valid number.");
            std::cin.clear();           // Reset the error flag
            std::cin.ignore(1000, '\n'); // Clear the bad data out of the pipeline
            continue;
        }

        // 2. Check for exit condition BEFORE saving data
        if (score == -1) {
            break;
        }

        // 3. Range validation
        if (score < 0 || score > 100) {
            std::println("⚠️ Score must be between 0 and 100.");
            continue;
        }

        scores.push_back(score);
    }

    // Edge case handling if user exits immediately
    if (scores.empty()) {
        std::println("No scores entered. Exiting.");
        return 0;
    }

    // 4. Modern C++23 Math Execution
    double total = std::reduce(scores.begin(), scores.end(), 0.0); // Modern, parallelizable alternative to accumulate
    
    // C++20 Ranges allows us to grab min and max instantly in one line without manual loops!
    auto [min_it, max_it] = std::ranges::minmax(scores); 

    // 5. Calculate Median
    std::ranges::sort(scores); // Clean C++20 range sorting (no .begin()/.end() mess!)
    size_t size = scores.size();
    double median = (size % 2 != 0) ? scores[size / 2] : (scores[(size / 2) - 1] + scores[size / 2]) / 2.0;

    // 6. Python-style text formatting with C++23 std::println
    // The "{:.2f}" forces exactly 2 decimal places cleanly
    std::println("\n--- CLASS ANALYTICS ---");
    std::println("Total Students: {}", size);
    std::println("Class Average:  {:.2f}", total / size);
    std::println("Highest Score:  {:.2f}", max_it);
	std::println("Lowest Score:   {:.2f}", min_it);
    std::println("Median Score:   {:.2f}", median);

    return 0;
}
