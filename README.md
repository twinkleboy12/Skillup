# SKILLUP 1.0 — Learn. Play. Evolve.

Aplicação web progressiva para estudar Inglês, Francês e Espanhol.

## Incluído
- 210 aulas iniciais: 70 por idioma, organizadas em 10 unidades.
- Exercícios de vocabulário, frases e tradução.
- Pronúncia através da síntese de voz do navegador/dispositivo.
- XP, níveis, estatísticas, conquistas e progresso local.
- Splash screen de 10 segundos.
- Interface responsiva para telemóvel e computador.
- Service worker para cache e utilização posterior offline.

## Publicar no GitHub Pages
1. Cria um repositório público no GitHub.
2. Extrai o conteúdo desta pasta para a raiz do repositório.
3. Abre **Settings → Pages**.
4. Em **Build and deployment**, escolhe **Deploy from a branch**.
5. Seleciona `main` e `/ (root)`, depois guarda.
6. Aguarda a publicação e abre o endereço indicado pelo GitHub Pages.

## Ficheiros
- `index.html`: estrutura da aplicação.
- `style.css`: design responsivo.
- `app.js`: navegação, aulas, áudio e progresso.
- `lessons.js`: catálogo de 210 aulas.
- `manifest.json`: configuração PWA.
- `sw.js`: cache offline.
- `assets/icon.svg`: ícone.

## Áudio e funcionamento offline
A pronúncia usa `SpeechSynthesis` e as vozes instaladas/disponíveis no dispositivo. A disponibilidade e qualidade variam por navegador e sistema operativo; algumas vozes podem precisar de ser descarregadas. A interface e as aulas podem ser usadas offline depois de carregadas e guardadas em cache. As vozes de síntese podem não funcionar offline em todos os dispositivos.

## Dados
O progresso fica guardado localmente no navegador (`localStorage`). Não existe conta nem servidor. Limpar os dados do navegador pode apagar o progresso.

## Créditos
Desenvolvido por **Jackson Rodrigues**.
© 2026 SKILLUP. Todos os direitos reservados.

**Nota:** conteúdo introdutório da versão 1.0; não é um curso certificado. Recomenda-se revisão linguística/pedagógica antes de o apresentar como curso formal.
