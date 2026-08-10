{
  description = "Dev shell para Pybot";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = import nixpkgs { inherit system; };

        pythonEnv = pkgs.python3.withPackages (ps: with ps; [
          pypdf
          python-docx
          langchain-text-splitters
          sentence-transformers
          chromadb
          fastapi
          uvicorn
          requests
          uv
          python-multipart
        ]);
      in
      {
        devShells.default = pkgs.mkShell {
          buildInputs = [ pythonEnv ];

          shellHook = ''
            echo "Ambiente Python pronto. Python: $(python3 --version)"
         '';
        };
      });
}
          
