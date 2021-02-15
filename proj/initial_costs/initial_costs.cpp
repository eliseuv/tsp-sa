#include "tsp_sa.hpp"

MAIN_FUNCTION
{
    // Parameters
    size_t node_count = 2048;
    Real rho = 0.8;
    size_t n_samples = std::pow(2, 10);

    // PRNG
    MT19937 gen(randomSeed());

    // Parse arguments
    PARSE_ARGS(node_count, rho, n_samples);
    io::csvStream(std::cout,    STR_VAR(node_count),
                                STR_VAR(rho),
                                STR_VAR(n_samples));

    // Output file
    std::string output_filename = io::filename({"data/domain2D,type=uniform",
                                                // STR_VAR(node_count),
                                                STR_VAR(n_samples),
                                                "(node_count,initial_cost_avg,initial_cost_var).csv"});
    std::cout << STR_VAR(output_filename) << std::endl;

    std::vector<Real> initial_costs(n_samples);

    for (size_t n = 0; n < n_samples; n++) {

        // Domain
        topo::EuclideanSpace2D domain(node_count);
        // domain.distributeCorrelatedCoords(gen, rho);
        domain.distributeUniformly(gen);

        initial_costs[n] = graph::defaultHCycleCost(domain);

        auto [initial_cost_avg, initial_cost_var] = stats::vectorAverageVariance(initial_costs, n);
        io::csvStream(std::cout, n, node_count, initial_cost_avg, initial_cost_var);

    }

    auto [initial_cost_avg, initial_cost_var] = stats::vectorAverageVariance(initial_costs);

    // Save data
    std::ofstream output_file(output_filename, std::ios::app);
    output_file << io::floatingPrecision<Real>;
    io::csvStream(output_file, node_count, initial_cost_avg, initial_cost_var);
    output_file.close();

}