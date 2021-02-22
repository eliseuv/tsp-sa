#include "tsp_sa.hpp"

MAIN_FUNCTION
{
    // Parameters
    size_t node_count = 2048;
    std::vector<Real> betas = logspace(-2, 7, 100, 10);
    size_t n_samples = std::pow(2, 22);
    int run_id = 0;
    Real rho = 1.0;

    // PRNG
    MT19937 gen(randomSeed());

    // Parse arguments
    PARSE_ARGS(node_count, n_samples, run_id, rho)
    io::csvStream(std::cout,    STR_VAR(node_count),
                                STR_VAR(n_samples),
                                STR_VAR(run_id),
                                STR_VAR(rho));

    // Output file
    std::string output_filename = io::filename({"data/domain2D,type=uniform,moves=simpleswap",
                                                STR_VAR(node_count),
                                                STR_VAR(rho),
                                                STR_VAR(n_samples),
                                                STR_VAR(run_id),
                                                "(beta,cost_avg,cost_var).csv"});
    std::cout << STR_VAR(output_filename) << std::endl;

    // Domain
    topo::EuclideanSpace2D domain(node_count);
    // domain.distributeUniformly(gen);
    domain.distributeCorrelatedCoords(gen, rho);

    // Hamiltonian Cycle
    graph::KWGraph kwgraph(domain.metricMatrix());
    graph::HCycle hcycle(kwgraph);
    graph::HCycle::SimpleSwap mcmc(hcycle);

    for (Real beta : betas) {
        Metropolis metropolis(beta);
        metropolis.sample(mcmc, n_samples);

        Real cost_avg, cost_var;
        std::tie(cost_avg, cost_var) = metropolis.energyStats(mcmc, n_samples);

        io::csvStream(std::cout, beta, cost_avg, cost_var);

        // Save data
        std::ofstream output_file(output_filename, std::ios::app);
        output_file << io::floatingPrecision<Real>;
        io::csvStream(output_file, beta, cost_avg, cost_var);
        output_file.close();

    }

}