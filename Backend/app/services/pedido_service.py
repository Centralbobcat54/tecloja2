from datetime import datetime
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.pedido import Cliente, Pedido, ItemPedido
from app.models.produto import Produto
from app.schemas.pedido_schema import PedidoFormSchema, PedidoSchema
from app.schemas.mappers import Mapper
from app.exceptions import ResourceNotFoundException, BusinessException

class PedidoService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def realizar_pedido(self, form: PedidoFormSchema) -> PedidoSchema:
        # async with session.begin() inicia a transação ativa no banco.
        # Qualquer falha ou exceção dentro do escopo dispara ROLLBACK automático!
        async with self.session.begin():
            # 1. Validar existência do Cliente
            cliente = await self.session.get(Cliente, form.cliente_id)
            if not cliente:
                raise ResourceNotFoundException(f"Cliente {form.cliente_id} não cadastrado.")

            # 2. Instanciar novo Pedido
            pedido = Pedido(
                cliente=cliente,
                status="PAGO",
                data_pedido=datetime.utcnow(),
                itens=[]
            )
            self.session.add(pedido)

            # 3. Processar itens, validar estoque e debitar saldo físico
            for item_form in form.itens:
                produto = await self.session.get(Produto, item_form.produto_id)
                if not produto:
                    raise ResourceNotFoundException(f"Produto {item_form.produto_id} não encontrado no catálogo.")

                # Regra de Ouro: Checar estoque físico
                if produto.estoque < item_form.quantidade:
                    raise BusinessException(
                        f"Estoque insuficiente para o eletrônico '{produto.nome}'. "
                        f"Solicitado: {item_form.quantidade}, Disponível: {produto.estoque}."
                    )

                # Debitar estoque físico do produto
                produto.estoque -= item_form.quantidade

                # Instanciar registro de ItemPedido com cópia histórica de preço
                item_pedido = ItemPedido(
                    pedido=pedido,
                    produto=produto,
                    quantidade=item_form.quantidade,
                    preco_unitario=produto.preco  # Copia preço ATUAL (histórico de venda)
                )
                pedido.itens.append(item_pedido)

            # Grava fisicamente na base e executa o commit implícito no encerramento do bloco 'begin'
            await self.session.flush()

        # Recarrega relações necessárias para o mapeamento DTO
        return Mapper.pedido_to_schema(pedido)
