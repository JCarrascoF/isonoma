# Isonoma — Definición Funcional de Producto

## 1. Propósito y principio rector

Isonoma ayuda a cualquier ciudadano sin formación jurídica a consultar, comprender e investigar qué leyes multi-nivel (UE, estatal, autonómica, municipal y jurisprudencia/doctrina pública) y procedimientos administrativos aplican a una situación real, preparar y anonimizar en local la documentación de su caso y apoyarse de forma segura en cualquier IA, siempre con citas literales verificables y privacidad total.

- **Autosuficiencia ciudadana legítima:** facilita la investigación normativa y preparación procedimental inicial a la que cualquier persona tiene derecho por iniciativa propia; no constituye consejo jurídico vinculante ni sustituye la opción de acudir a un abogado o especialista.
- **Soberanía de despliegue:** ejecutable en local por individuos (*self-hosters*) sin terceros, o servido por asociaciones, colectivos, clínicas jurídicas e instancias públicas orientadas al ciudadano desde el navegador.
- **Revelación progresiva (ciudadano primero, auditoría después):** la vista principal responde *qué ocurre*, *qué hacer hoy* y *en qué plazo* en lenguaje llano, sin mostrar códigos BOE, hashes ni párrafos legales densos salvo que el usuario abra la vista de verificación.
- **Bilingüismo paralelo (`EN | ES`):** toda la interfaz de usuario y documentación pública mantiene español e inglés en paralelo como idiomas de primera clase.

## 2. Capacidades principales

1. **Entrada guiada sin jerga jurídica:** relato libre de la situación cotidiana, enrutamiento determinista hacia el pack normativo del ámbito correspondiente (o aviso explícito si el caso queda fuera de los packs cargados) y preguntas binarias posteriores que sitúan al ciudadano en el nodo exacto del procedimiento.
2. **Hoja de ruta accionable:** veredicto claro, secuencia visual compacta, lista concreta de acciones y plazo clave.
3. **Aportación de pruebas y anonimización local (`antiquarIO`):** conversión de documentos reales del caso a Markdown limpio óptimo para IA con eliminación local de datos personales (`[PERSON_1]`, `[ID_DOC_1]`, `[ADDRESS_1]`, etc.) antes de salir hacia terceros.
4. **Triple vía segura hacia IA:** uso con modelo local, conexión vía API / Open MCP o descarga de un dossier portable autocontenido (*Clean Case Bundle*, `.md`) con relato y pruebas 100 % anonimizados junto a los artículos literales vigentes, condiciones y plazos.
5. **Verificación normativa y alerta de reforma (*Regulatory Drift*):** acceso bajo demanda al texto literal oficial, aristas tipadas (`implements`, `cites`, `interprets`, `supersedes`), enlace al boletín oficial y aviso explícito por `SHA-256` cuando cambia una norma base.

## 3. Exclusiones permanentes de producto

- Sin consejo jurídico vinculante ni sustitución de asistencia letrada profesional.
- Sin generación libre por LLM de artículos o plazos no anclados en el paquete `.sqlite`.
