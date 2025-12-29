{
  description = "Simulated Annealing for TSP development environment";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs =
    {
      self,
      nixpkgs,
      flake-utils,
    }:
    flake-utils.lib.eachDefaultSystem (
      system:
      let
        pkgs = nixpkgs.legacyPackages.${system};
      in
      {
        devShells.default = pkgs.mkShell {
          buildInputs = with pkgs; [
            # Compiler
            gcc

            # Build tools
            gnumake

            # Libraries
            eigen

            # Python
            python3

            # Task Spooler
            ts
          ];

          shellHook = ''
            gcc --version
            python3 --version
            ts -V
          '';
        };
      }
    );
}
