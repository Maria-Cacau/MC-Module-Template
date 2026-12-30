# MC-Module-Template

[![CI](https://img.shields.io/github/actions/workflow/status/Maria-Cacau/MC-Module-Template/release.yml?branch=main&event=push&label=CI)](https://github.com/Maria-Cacau/MC-Module-Template/actions/workflows/release.yml?query=branch%3Amain)
![Python](https://img.shields.io/badge/python-3.13+-blue?logo=python)
[![License](https://img.shields.io/badge/license-CC%20BY--NC%204.0-brightgreen)](./LICENSE)

Ponto de partida de todo módulo Python da Maria Cacau publicado no PyPI. Já traz o pacote, os testes e os workflows de
PR e de release.

<details>
<summary>Índice</summary>

- [1. Criar o repositório](#1-criar-o-repositório)
- [2. Trocar os nomes](#2-trocar-os-nomes)
- [3. Configurar o repositório](#3-configurar-o-repositório)
- [4. Conferir](#4-conferir)

</details>

## 1. Criar o repositório

```bash
gh repo create Maria-Cacau/MC-<Nome> --public --template Maria-Cacau/MC-Module-Template
```

## 2. Trocar os nomes

| Onde | Trocar |
|---|---|
| `src/maria_cacau_module/` | O nome da pasta, para `maria_cacau_<nome>` |
| `pyproject.toml` | `name`, `description`, `Repository`, `packages` e `known-first-party` |
| `tests/test_import.py` | Os imports do pacote |
| `README.md` | Este texto, pelo do módulo |

O `name` do pacote é `maria-cacau-<nome>`. Nomes curtos, como `mc-x`, costumam já ter dono no PyPI.

## 3. Configurar o repositório

O template copia só os arquivos. Siga o
[checklist de repositório novo](https://github.com/Maria-Cacau/Maria-Cacau-Docs/blob/main/workflow/novo-repositorio.md)
para as configurações, as labels e as proteções.

Antes da primeira release, crie o environment `pypi` no repositório e cadastre o módulo no PyPI como *pending trusted
publisher*, com o workflow `release.yml`.

## 4. Conferir

```bash
python -m pip install -e ".[test]"
python -m pytest
```

O módulo chama um serviço externo? O substituto dele para os testes fica em `testing/`, dentro do pacote, para quem usa
o módulo também poder testar.

## Autor

<table>
    <tr>
        <td align="center">
            <a href="https://github.com/Gui25Reis">
                <img src="https://avatars1.githubusercontent.com/u/48360732" width="100px;" alt="Foto do Gui Reis no GitHub"/><br>
                <sub>
                    <b>Gui Reis</b>
                </sub>
            </a>
        </td>
    </tr>
</table>
