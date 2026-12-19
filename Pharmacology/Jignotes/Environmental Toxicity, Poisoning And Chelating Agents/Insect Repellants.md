---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1374
---

# Insect Repellants

### Overview of Insect Repellants

Insect repellants are chemical or biological agents designed to repel biting insects such as mosquitoes, [[ticks]], and flies. Their primary therapeutic objective is not necessarily to kill the insects, but rather to deter them from landing and biting, thereby preventing the spread of vector-borne diseases. 

### Classification of Active Ingredients

Insect repellants can be broadly classified into synthetic chemicals and naturally derived substances (also known as biopesticides). 

| Category | Active Ingredient | Characteristics & Usage |
| :--- | :--- | :--- |
| **Synthetic Chemicals** | [[Insect Repellants\|DEET]] (*N,N-diethyl-meta-toluamide*) | Highly effective and widely used. Applied directly to the human skin or clothing. |
| | Picaridin | Synthetic repellent; highly effective alternative to DEET. |
| **Biopesticides (Natural)** | IR3535 | Naturally derived substance functioning as an effective biopesticide. |
| | Oil of lemon eucalyptus | Plant-derived repellent; functions as a natural biopesticide. |
| **Pyrethroids / Insecticides** | [[Permethrin]] | Effective against mosquitoes and flies. It is typically applied to clothing rather than bare skin, often used in conjunction with a skin-based repellent. Also used to treat [[scabies]] and [[pediculosis]]. |
| | Prallethrin | A pyrethroid insecticide most commonly formulated as a 1.6% w/w liquid vaporizer for household mosquito control. |

> [!warning] Diagram Alert
> Classification and mechanisms of common insect repellants including application sites (skin vs. clothing vs. environmental)

### Specific Pharmacological Agents

#### 1. Permethrin
*   **Nature:** A broad-spectrum and highly potent pyrethroid insecticide. 
*   **Mechanism of Action:** Causes neurological paralysis in insects by delaying membrane depolarization.
*   **Application:** When used for repelling, it is generally applied to clothing as sprays. 
*   **Toxicity:** Toxicity in humans is very low, as systemic absorption through the skin is minimal.

#### 2. Prallethrin
*   **Nature:** A synthetic pyrethroid insecticide.
*   **Application:** Widely utilized in domestic settings as a household liquid vaporizer (commonly 1.6% w/w) to repel and control indoor mosquitoes.

### Formulations and Drug Delivery

Insect repellants are available in various formulations designed for specific applications:
*   **Topical preparations:** Lotions, wipes, and skin sprays.
*   **Fabric/Clothing treatments:** Aerosol sprays (especially for permethrin).
*   **Environmental control:** Liquid vaporizers (e.g., prallethrin).

### Toxicity and Safety Considerations

While generally safe when used as directed, the systemic absorption of repellents can lead to adverse effects. 
*   **Mechanism of Toxicity:** Prolonged or inappropriate use can lead to bioaccumulation and [[Biotransformation - Phase I|biotransformation]] of the chemicals in the human body, which is responsible for potential [[Folate#Toxicity|toxicity]].
*   **Clinical Precaution:** All insect repellants must be used cautiously and strictly according to the manufacturer's instructions to prevent systemic neurological or dermatological side effects.

***

### Mnemonic for Common Insect Repellants
To remember the common active ingredients, use the mnemonic **"P-POD-I"**:
*   **P** - Picaridin / Permethrin / Prallethrin
*   **P** - Pyrethroid insecticide
*   **O** - Oil of lemon eucalyptus
*   **D** - DEET
*   **I** - IR3535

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
