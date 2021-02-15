#include "tsp_sa.hpp"

MAIN_FUNCTION
{
    // Parameters
    size_t node_count = 2048;
    std::vector<Real> betas = logspace(-2, 7, 250, 10);
    size_t n_samples = std::pow(2, 22);

    // PRNG
    MT19937 gen(randomSeed());

    // Parse arguments
    PARSE_ARGS(node_count, n_samples)
    io::csvStream(std::cout,    STR_VAR(node_count),
                                STR_VAR(n_samples));

    // Output file
    std::string output_filename = io::filename({"data/domain2D,type=uniform,moves=twist",
                                                STR_VAR(node_count),
                                                STR_VAR(n_samples),
                                                // STR_VAR(n_steps),
                                                "(beta,cost_avg,cost_var,spec_heat).csv"});
    std::cout << STR_VAR(output_filename) << std::endl;


    // Domain
    topo::EuclideanSpace2D domain(node_count);
    domain.distributeUniformly(gen);

    // Hamiltonian Cycle
    graph::KWGraph kwgraph(domain.metricMatrix());
    graph::HCycle hcycle(kwgraph);
    graph::HCycle::Twist mcmc(hcycle);

    for (Real beta : betas) {
        Metropolis metropolis(beta);
        metropolis.sample(mcmc, n_samples);

        Real cost_avg, cost_var;
        std::tie(cost_avg, cost_var) = metropolis.energyStats(mcmc, n_samples);

        Real spec_heat = beta*beta*cost_var;
        io::csvStream(std::cout, beta, cost_avg, cost_var, spec_heat);

        // Save data
        std::ofstream output_file(output_filename, std::ios::app);
        output_file << io::floatingPrecision<Real>;
        io::csvStream(output_file, beta, cost_avg, cost_var, spec_heat);
        output_file.close();

    }

}