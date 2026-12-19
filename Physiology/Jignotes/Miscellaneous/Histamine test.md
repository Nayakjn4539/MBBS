---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1522
---
# Histamine test

### Histamine Test for Gastric Acid Secretion

**Principle and Mechanism of Action**
Historically, the histamine test was the first standard stimulant test used to evaluate the acid output capacity of the stomach. [[Histamine]] acts as a potent stimulator of gastric acid secretion through the following sequence:
1. Histamine (naturally secreted by enterochromaffin-like cells or ECL cells) binds to H2 receptors on the basolateral membrane of [[parietal cells]].
2. This binding activates adenylate cyclase, leading to an increase in intracellular [[cyclic AMP]] ([[Adenylyl Cyclase-cAMP System|cAMP]]).
3. cAMP acts as a second messenger, stimulating [[protein kinase]].
4. Protein kinase increases the activity of the H+-K+ ATPase (proton pump) at the apical membrane, resulting in robust [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] (HCl) secretion into the gastric lumen.

> [!warning] Diagram Alert
> flow chart showing the mechanism of histamine binding to H2 receptors on parietal cells, raising cAMP, and activating the H+-K+ ATPase proton pump

---

### Procedure
The histamine test is performed as a specialized gastric function test to measure the maximum acid output (MAO).

| Step | Action | Description |
| :--- | :--- | :--- |
| **1** | **Patient Preparation** | The patient is typically fasting. A Ryle's tube (nasogastric tube) is inserted into the stomach to aspirate gastric content. |
| **2** | **Stimulant Injection** | **0.01 mg/kg body-weight** of histamine phosphate is injected subcutaneously. |
| **3** | **Safety Precaution** | A simultaneous administration of an antihistaminic agent is strictly required to block systemic H1 receptors and prevent severe untoward side effects (e.g., hypotension, bronchospasm, anaphylactic-like reactions). |
| **4** | **Sample Collection** | Up to 10 mL of gastric juice is aspirated every 10 minutes for 1 hour. |
| **5** | **Analysis** | The collected samples are analyzed to calculate the total acid output over the given time. |

---

### Clinical Indications
The test is primarily utilized to assess the size of the parietal cell mass and its ability to secrete acid.

**Mnemonic to remember indications: PAD**
*   **P** - [[Pernicious anemia]] (Helps confirm achlorhydria due to autoimmune destruction of parietal cells)
*   **A** - Assessing maximum acid output (especially evaluated after duodenal surgery)
*   **D** - Degeneration of spinal cord (Specifically, subacute combined degeneration of spinal cord which is associated with Vitamin B12 deficiency and secondary to loss of [[Vitamin B12|intrinsic factor]])

---

### The [[Histalog Test]] (Betazole Test)
Because the traditional histamine test carries significant risks of systemic side effects, the **Histalog test** was developed as a safer, preferred alternative.

*   **Stimulant Used:** Histalog (also known as Betazole), an analog of histamine.
*   **Dosage:** **1.5 mg/kg** injected subcutaneously.
*   **Major Advantage:** It primarily targets H2 receptors with minimal H1 receptor activity. Therefore, it **does not require the simultaneous administration of an antihistaminic agent**.
*   **Protocol:** The collection and analysis methodology remains identical to the classical histamine test (aspirating samples every 10 minutes for 1 hour to measure gastric acid output).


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
