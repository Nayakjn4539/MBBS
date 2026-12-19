---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 285
---

# Absorption of Carbohydrates

### Principles of Carbohydrate Absorption

Only **[[monosaccharides]]** (such as **[[glucose]]**, **[[galactose]]**, and **[[fructose]]**) can be absorbed by the **intestinal mucosal cells** (also known as **[[Absorption of Carbohydrates|enterocytes]]**). Complex carbohydrates, including **[[disaccharides]]** and **polysaccharides**, must be fully hydrolyzed by digestive enzymes prior to absorption. 

After absorption, the **monosaccharides** are carried directly to the liver via the **portal circulation**.

#### Rate of Absorption
The intestinal absorption rate varies significantly among different monosaccharides. The relative order of absorption speed is:
**Galactose** > **Glucose** > **Fructose** > **[[Mannose]]** > **[[Pentoses]]**

*Mnemonic to remember the rate of absorption:*
**Ga**lactic **Glu**e **Fru**strates **Man**y **P**eople 
*(**Ga**lactose > **Glu**cose > **Fru**ctose > **Man**nose > **P**entoses)*

---

### Mechanisms of Absorption

The transport of sugars across the **enterocyte** occurs in two distinct phases: uptake from the intestinal lumen into the cell, and release from the cell into the capillaries.

> [!warning] Diagram Alert
> mechanism of absorption of monosaccharides by intestinal mucosal cells showing SGLT-1 and GLUT-5 on the luminal side, GLUT-2 on the basolateral side, and the Na+-K+ ATPase pump

#### 1. Luminal Uptake (Intestinal Lumen to Enterocyte)

**A. Secondary Active Transport (Co-transport)**
*   **Target Sugars:** **Glucose** and **Galactose**
*   **Transporter:** **Sodium Dependent Glucose Transporter-1** (**[[SGLT|SGLT-1]]**)
*   **Mechanism:** This is a carrier-mediated **symport** mechanism. The carrier protein binds both sodium (Na+) and the sugar molecule, transporting them together into the cell against the sugar's concentration gradient.
*   **Energy Source:** This process utilizes **[[secondary active transport]]**. The energy is not used directly at the transporter but is provided indirectly by the **Na+-K+ ATPase pump** located on the basolateral membrane. This pump actively pushes Na+ out of the cell (using ATP), creating a steep inward sodium concentration gradient that drives the **SGLT-1** transporter.

**B. Facilitated Diffusion**
*   **Target Sugar:** **Fructose**
*   **Transporter:** **Glucose Transporter Type 5** (**[[Glucose Transporters|GLUT-5]]**)
*   **Mechanism:** Fructose is absorbed down its concentration gradient via a sodium-independent **[[facilitated diffusion]]** process. 

#### 2. Basolateral Release (Enterocyte to Bloodstream)

*   **Target Sugars:** All absorbed **monosaccharides** (**glucose**, **galactose**, **fructose**)
*   **Transporter:** **Glucose Transporter Type 2** (**GLUT-2**)
*   **Mechanism:** This transporter operates on the basolateral membrane (the side facing the capillaries). It relies on sodium-independent **facilitated diffusion** (a uniport system) to move sugars out of the cell and into the **portal vein**. 
*   **Ping-Pong Mechanism:** **Glucose** binds to the transporter on the inner side, causing a conformational change that closes the inner site and opens the outer site, releasing the sugar into the interstitial space.

---

### Key Transporters in Carbohydrate Absorption

| Transporter | Transport Type | Primary Substrates | Tissue Location |
| :--- | :--- | :--- | :--- |
| **SGLT-1** | **Secondary active transport** (Na+ symport) | **Glucose**, **Galactose** | Luminal side of small intestine, kidney |
| **[[SGLT\|SGLT-2]]** | **Secondary active transport** (Na+ symport) | **Glucose** | Kidney (**[[Proximal convoluted tubule]]**) |
| **GLUT-5** | **Facilitated diffusion** (Na+ independent) | **Fructose** | Luminal side of small intestine, testes, sperm |
| **GLUT-2** | **Facilitated diffusion** (Uniport) | **Glucose**, **Galactose**, **Fructose** | Basolateral intestinal membrane, liver, pancreatic β-cells, kidney |

---

### Clinical Significance & Applications

#### 1. Oral Rehydration Therapy (ORT)
The physiological coupling of sodium and glucose via the **SGLT-1** transporter is the biochemical basis for **[[Oral Rehydration Therapy]]** (**ORT**). 
*   In conditions causing severe **[[Epidemiology & control of acute diarrheal disease|diarrhea]]** and **dehydration** (such as **[[cholera]]**), the intestinal mucosa loses massive amounts of fluid and electrolytes.
*   Administering an **oral rehydration fluid** containing *both* **glucose** and sodium ensures optimal functioning of the **SGLT-1** transporter. 
*   The co-transport of glucose and sodium creates an osmotic gradient that pulls water back into the body, rapidly replenishing lost fluids and electrolytes.

#### 2. Transport Defects and Malabsorption
*   **Glucose-Galactose Malabsorption**: A rare genetic defect in the **SGLT-1** transporter leads to an inability to absorb these sugars, resulting in severe **osmotic diarrhea**, **dehydration**, and failure to thrive in neonates.
*   **Congenital Renal Glycosuria**: A defect in the **SGLT-2** transporter (responsible for glucose reabsorption in the kidney) causes isolated **[[glycosuria]]** despite normal blood glucose levels.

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
