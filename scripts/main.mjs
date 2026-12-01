import { ligarCompatV14 } from "./compat-v14.mjs";

const MODULE_ID = "libertacao-de-valkaria-t20";

Hooks.once("init", () => {
	ligarCompatV14();
	console.log(`${MODULE_ID} | Jornada Heroica: A Libertação de Valkaria carregada (Foundry v${game.release?.generation ?? "?"})`);
});
