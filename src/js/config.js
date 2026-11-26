/* ============================================================
   SOMOSTRAX: CONFIGURAÇÃO DO SITE
   Edite este arquivo (não precisa mexer no resto do código).
   Tudo que ficar vazio simplesmente não aparece, ou avisa o visitante com honestidade.
   ============================================================ */
window.STX = {
  /* WhatsApp da SOMOSTRAX: somente números, com país e DDD. Exemplo: "5551999999999".
     Vazio = o botão flutuante avisa que o canal ainda não está disponível. */
  WHATSAPP_NUMBER: "",
  WHATSAPP_MESSAGE: "Olá! Vim pelo site da SOMOSTRAX e quero conversar sobre o diagnóstico gratuito.",

  /* E-mail público de contato (aparece no rodapé e na página do diagnóstico quando preenchido). */
  CONTACT_EMAIL: "",

  /* DESTINO DO FORMULÁRIO DO DIAGNÓSTICO (CRM da MODTRAX, n8n, Make, Zapier, API própria...).
     O site envia um POST com JSON (formato descrito no README).
     Vazio = o formulário NÃO finge envio: mostra "pedido não enviado" e oferece copiar/WhatsApp/e-mail. */
  FORM_ENDPOINT: "",
  FORM_METHOD: "POST",
  FORM_HEADERS: {},          // ex.: { "Authorization": "Bearer SEU_TOKEN" } (use só tokens públicos/limitados)

  /* Redes sociais: preencha só as que existirem (URL completa começando com https://). */
  SOCIAL: { instagram: "", linkedin: "", youtube: "", behance: "", tiktok: "", vimeo: "" }
};
