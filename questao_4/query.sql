SELECT
    nome,
    assunto,
    data_abertura
FROM clientes cl
INNER JOIN processos pr ON pr.id_cliente = cl.id_cliente
WHERE estado = 'SP'
    AND EXTRACT(YEAR FROM data_abertura) = 2023;