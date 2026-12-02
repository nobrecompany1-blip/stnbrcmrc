# Site da Nobre — como publicar

O site fica em `index.html`. As imagens, ícones e scripts ficam em `assets/` (só neste computador).

## Atualizar o site no ar

1. Faça a mudança no `index.html` (ou nas imagens em `assets/`).
2. Monte a pasta de publicação:

   ```bash
   python build.py
   ```

3. Salve e envie para o GitHub:

   ```bash
   git add -A
   git commit -m "Descreva a mudança"
   git push
   ```

4. No cPanel da HostGator: **Git™ Version Control** > o repositório do site > **Pull or Deploy** >
   **Update from Remote** e depois **Deploy HEAD Commit**.

O `.cpanel.yml` copia só o conteúdo de `publicar/` para o `public_html`. Ele não apaga nada:
subdomínios, `.htaccess` e outros arquivos continuam como estão.
