from app.schemas.produto_schema import ProdutoSchema
from app.schemas.pedido_schema import PedidoSchema, ItemPedidoSchema

class Mapper:

    @staticmethod
    def produto_to_schema(p):
        return ProdutoSchema(
            id=p.id,
            nome=p.nome,
            descricao=p.descricao,
            preco=p.preco,
            estoque=p.estoque,
            categoria_id=p.categoria_id,
            categoria_nome=p.categoria.nome
        )

    @staticmethod
    def pedido_to_schema(ped):
        itens_dto = []
        valor_total = 0

        for item in ped.itens:
            subtotal = item.preco_unitario * item.quantidade
            valor_total += subtotal

            itens_dto.append(ItemPedidoSchema(
                id=item.id,
                produto_id=item.produto_id,
                produto_nome=item.produto.nome,
                quantidade=item.quantidade,
                preco_unitario=item.preco_unitario,
                subtotal=subtotal
            ))

        return PedidoSchema(
            id=ped.id,
            data_pedido=ped.data_pedido,
            status=ped.status,
            cliente_id=ped.cliente_id,
            cliente_nome=ped.cliente.nome,
            itens=itens_dto,
            valor_total=valor_total
        )
