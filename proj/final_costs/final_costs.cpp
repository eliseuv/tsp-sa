#include "tsp_sa.hpp"

MAIN_FUNCTION
{
    // Parameters
    size_t node_count = 2048;
    Real initial_beta = 1e0;
    Real final_beta = 1e7;
    size_t total_samples = std::pow(2, 24);
    size_t n_steps = 1024;
    size_t n_runs = 60;
    // Real rho = 0.9;
    // const Real sigma = 1.0/std::sqrt(12);
    Real gamma = 5.0;
    Real x_0 = 1e-1;

    // PRNG
    MT19937 gen(randomSeed());

    // Parse arguments
    PARSE_ARGS(node_count, initial_beta, final_beta, total_samples, n_steps, gamma, x_0, n_runs)
    io::csvStream(std::cout,    STR_VAR(node_count),
                                STR_VAR(initial_beta),
                                STR_VAR(final_beta),
                                STR_VAR(total_samples),
                                STR_VAR(n_steps),
                                STR_VAR(gamma),
                                STR_VAR(x_0),
                                STR_VAR(n_runs));

    size_t n_samples = static_cast<size_t>(static_cast<double>(total_samples)/static_cast<double>(n_steps));
    Real alpha = std::pow(final_beta/initial_beta, 1.0/(n_steps-1));
    Real actual_final_beta;// = std::pow(alpha, n_steps-1)*initial_beta;
    // Output file
    std::string output_filename = io::filename({"data/domain2D,type=plaw_radial,moves=simpleswap",
                                                STR_VAR(node_count),
                                                // STR_VAR(rho),
                                                STR_VAR(x_0),
                                                STR_VAR(initial_beta),
                                                STR_VAR(final_beta),
                                                STR_VAR(total_samples),
                                                STR_VAR(n_steps),
                                                STR_VAR(n_runs),
                                                "(gamma,norm_final_cost_avg,norm_final_cost_var,alpha,actual_final_beta).csv"});
    std::cout << STR_VAR(output_filename) << std::endl;

    // Statistics
    std::vector<Real> final_costs(n_runs, 0);

    for (size_t n = 0; n < n_runs; n++) {
        std::cout << "System " << n << std::endl;

        // Domain
        topo::EuclideanSpace2D domain(node_count);

        // domain.distributeUniformly(gen);
        // NormalDistribution dist(0, sigma);

        // UniformRealDistribution dist(-0.5, 0.5);
        // domain.distributeCorrelatedCoords(gen, dist, rho);

        PowerLawDistribution plaw_dist(gamma, x_0);
        domain.distributeRadially(gen, plaw_dist);

        // SymmetricPowerLawDistribution plaw_dist(gamma, x_0);
        // domain.setAllCoordsFromDist(plaw_dist, gen);

        // Gnuplot gplt;
        // domain.plot(gplt);
        // return 0;

        // Hamiltonian Cycle
        graph::KWGraph kwgraph(domain.metricMatrix());
        graph::HCycle hcycle(kwgraph);
        graph::HCycle::SimpleSwap mcmc(hcycle);

        // Annealing
        Annealer sampler(initial_beta, Annealer::geometricCooling(alpha));
        sampler.annealFixedSteps(mcmc, n_samples, n_steps);

        actual_final_beta = sampler.beta();
        final_costs[n] = hcycle.cost()/graph::defaultHCycleCost(domain);

        auto [final_cost_avg, final_cost_var] = stats::vectorAverageVariance(final_costs, n+1);
        io::csvStream(std::cout, gamma, final_cost_avg, final_cost_var, alpha, actual_final_beta);

        // std::cin.get();

    }

    auto [final_cost_avg, final_cost_var] = stats::vectorAverageVariance(final_costs);

    // Save data
    std::ofstream output_file(output_filename, std::ios::app);
    output_file << io::floatingPrecision<Real>;
    io::csvStream(output_file, gamma, final_cost_avg, final_cost_var, alpha, actual_final_beta);
    output_file.close();

}