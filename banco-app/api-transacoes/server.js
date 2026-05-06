const express = require("express");

const app = express();
app.use(express.json());

app.get("/", (req, res) => {
  res.json({
    servico: "Microsserviço de Transações",
    status: "online",
    porta: 3000
  });
});

app.post("/transacoes", (req, res) => {
  res.json({
    mensagem: "Transação simulada recebida com sucesso",
    dados: req.body
  });
});

app.listen(3000, () => {
  console.log("Serviço de transações rodando na porta 3000");
});