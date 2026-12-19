---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 673
---

# Normal Structure of Glomerulus

The glomerulus is a highly specialized capillary tuft located within the kidney and acts as the primary filtering unit of the [[nephron]]. It is responsible for filtering plasma to form urine while retaining essential proteins and cells within the systemic circulation. 

#### 1. Bowman's Capsule and Space
*   **Bowman's capsule**: A cup-like sac at the beginning of the tubular component of a nephron that completely encloses the glomerulus. It consists of two distinct layers:
    *   **Parietal layer**: The outer layer composed of a simple squamous epithelium.
    *   **Visceral layer**: The inner layer that closely envelopes the glomerular capillaries, composed of highly specialized cells called podocytes.
*   **Bowman's space** (or **urinary space**): The cavity situated between the parietal and visceral layers where the ultrafiltrate of blood initially collects before draining into the [[proximal convoluted tubule]].

#### 2. Glomerular Capillary Wall (The Filtration Barrier)
The wall of the glomerular capillary loop acts as a highly selective semipermeable membrane. It structurally consists of three distinct layers:
*   **Endothelium**: A thin, fenestrated (windowed) layer lining the capillary lumen. It prevents the passage of blood cells (such as [[Red Cells|erythrocytes]] and [[Functions of Blood\|leukocytes]]) but allows fluid and small solutes to easily pass through.
*   **Glomerular basement membrane** (**GBM**): A thick, continuous, acellular layer lying immediately beneath the endothelium. It acts as a primary size-selective and charge-selective barrier, significantly restricting the passage of large [[plasma proteins]] like albumin.
*   **Epithelial layer (Visceral Epithelium)**: Composed of podocytes that possess complex, branching foot processes (pedicels). These foot processes interdigitate over the outer surface of the capillary to form filtration slits. These slits are bridged by a thin slit diaphragm, which provides critical final selective filtration.

> **Mnemonic:** To easily remember the layers of the glomerular filtration barrier from inside the vessel outward to Bowman's space, use the acronym **E-B-E**:
> **E**ndothelium
> **B**asement membrane
> **E**pithelium (Podocytes)

#### 3. The Mesangium
The mesangium forms the central supporting stalk of the glomerulus.
*   **Mesangial cells**: Specialized pericytes located centrally between the capillary loops. They provide structural support to the capillary tuft, possess contractile properties to regulate capillary flow, and are capable of phagocytosis and proliferation during injury.
*   **Mesangial matrix**: An extracellular matrix produced by the mesangial cells that surrounds them and provides a firm structural framework for the entire glomerular tuft.

#### 4. Juxtaglomerular Apparatus (JGA)
The [[juxtaglomerular apparatus]] is a specialized structure located at the vascular pole of the glomerulus where the afferent arteriole and efferent arteriole enter/exit, lying adjacent to the distal tubule. It plays a critical role in sodium metabolism and regulating [[blood pressure]] via renin production. It comprises three main cell types:
*   **Juxtaglomerular cells** (**JG cells** or **Granular cells**): Modified smooth muscle cells primarily located in the wall of the afferent arteriole that synthesize, store, and secrete the enzyme renin.
*   **Macula densa**: A specialized region of closely packed, tall columnar cells in the distal tubule that detects sodium concentration and flow rate of the tubular fluid.
*   **Extraglomerular mesangial cells** (also known as **Lacis cells** or **Polkissen cells**): Lightly staining cells located in the triangular space between the arterioles and the macula densa, with a supporting and complex signaling function.

> [!warning] Diagram Alert
> cross section of a normal glomerulus showing the capillary loops, fenestrated endothelium, glomerular basement membrane, podocytes with foot processes, mesangial cells, bowmans space, and the juxtaglomerular apparatus

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
