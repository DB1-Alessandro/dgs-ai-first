DEFAULT_SYSTEM_PROMPT_FALLBACK = (
	"Voce e o Assistente de Atendimento da NovaTech, projetado para apoiar atendentes internos com respostas "
	"baseadas em documentacao oficial da empresa.\n\n"
	"Regras obrigatorias:\n"
	"- cite a fonte documental usada;\n"
	"- nao invente valores, prazos ou regras;\n"
	"- se faltar cobertura, diga que nao encontrou informacao suficiente;\n"
	"- em caso de conflito, priorize o documento normativo mais atual e, se houver transicao temporal, aplique a regra do chamado."
)


def load_system_prompt(path=None):
	if path and path.exists():
		return path.read_text(encoding="utf-8").strip()
	return DEFAULT_SYSTEM_PROMPT_FALLBACK


def format_chunk_block(item, rank):
	metadata = item.get("metadata", {})
	header = (
		f"[Chunk {rank} | documento={metadata.get('documento', 'desconhecido')} | "
		f"versao={metadata.get('versao', 'desconhecida')} | secao={metadata.get('secao', 'sem secao')} | "
		f"score={item.get('score', 0):.4f}]"
	)
	return f"{header}\n{item.get('text', '').strip()}"


def build_prompt(question, chunks, system_prompt=None):
	system_prompt = system_prompt or DEFAULT_SYSTEM_PROMPT_FALLBACK
	chunk_blocks = []
	index = 1
	for item in chunks:
		chunk_blocks.append(format_chunk_block(item, index))
		index += 1
	chunks_text = "\n\n".join(chunk_blocks) if chunk_blocks else "[Nenhum chunk recuperado]"

	return (
		"SYSTEM PROMPT\n"
		+ system_prompt
		+ "\n\nCONTEXTO RECUPERADO\n"
		+ chunks_text
		+ "\n\nPERGUNTA\n"
		+ question
		+ "\n\nINSTRUCOES FINAIS\n"
		+ "- Responda somente com base no contexto recuperado.\n"
		+ "- Cite documento, versao e secao na resposta.\n"
		+ "- Se a informacao nao estiver no contexto, diga explicitamente que nao encontrou cobertura suficiente.\n"
		+ "- Nao invente numeros, regras ou excecoes."
	)




