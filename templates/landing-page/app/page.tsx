const sections = [
  { title: "O problema", body: "[Descreva o problema real que o produto resolve.]" },
  { title: "Como funciona", body: "[Explique o método e o que o comprador recebe.]" },
  { title: "O que está incluso", body: "[Liste apenas entregáveis confirmados.]" }
];

export default function Home() {
  return <main>
    <section className="hero">
      <p className="eyebrow">[CATEGORIA / TIPO DE PRODUTO]</p>
      <h1>[Promessa específica e comprovável]</h1>
      <p className="lead">[Para quem é e o que está incluso.]</p>
      <a className="button" href="#offer">Conhecer o produto</a>
      <p className="fine">[Limitações, pré-requisitos ou observações importantes.]</p>
    </section>
    {sections.map(s => <section className="content" key={s.title}><h2>{s.title}</h2><p>{s.body}</p></section>)}
    <section className="offer" id="offer">
      <h2>Conheça o conteúdo completo</h2>
      <p>[Preço aprovado, condições e arquivos.]</p>
      <a className="button" href="[URL_DE_CHECKOUT_OU_CONTATO_APROVADA]">Quero conhecer</a>
      <p className="fine">Configure e teste o destino antes da publicação.</p>
    </section>
    <footer><p>[Marca] · [Contato] · [Links de termos e privacidade]</p></footer>
  </main>;
}
