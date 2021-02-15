#include "tsp_sa.hpp"

int main(int argc, char const** argv)
{
    // Parameters
    size_t node_count = 2048;
    size_t n_samples = 1024*node_count/2;
    Real beta = 1e-2;
    Real final_beta = 1e5;

    // Parse arguments in argv to parameters
    PARSE_ARGS(node_count, n_samples, beta, final_beta);
    io::csvStream(std::cout,    node_count,
                                n_samples,
                                beta,
                                final_beta);


    return 0;
}