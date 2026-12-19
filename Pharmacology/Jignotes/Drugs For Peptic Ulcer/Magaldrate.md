---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 779
---

# Magaldrate

**Note:** The specific drug **Magaldrate** is not explicitly mentioned in the provided sources. The following notes cover its parent drug class, **Antacids**, with a focus on **magnesium-plus-aluminum combination products** used for **[[Peptic Ulcer Disease]]**.

### **Antacids** Overview
*   **Mechanism of Action**: **Antacids** are weak bases that partially neutralize **gastric acid**, which helps in protecting the **stomach mucosa**. 
*   **Classification**:
    *   **Nonsystemic Antacids**: Include **aluminum hydroxide**, **[[magnesium hydroxide]]**, and **[[calcium carbonate]]**.
    *   **Systemic Antacids**: Include **[[sodium bicarbonate]]** and **[[sodium citrate]]**.

### Clinical Applications

#### 1. **Peptic Ulcer Disease**
*   **Clinical Rationale**: A **magnesium-plus-aluminum combination product** is commonly prescribed in the management of **peptic ulcer disease**, often in conjunction with an **H2 receptor blocker**.
*   **Symptomatic Relief vs. Healing**: By neutralizing acid, these agents provide rapid symptomatic relief of **gastric ulcers**. However, it is crucial to understand that while a patient may associate this prompt relief with a cure, the actual repair of the **gastric mucosa** takes several weeks to occur.

#### 2. **[[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]]** (**GERD**)
*   **Rapid Action**: **Antacids** are occasionally used in **GERD** because they are rapid-acting. 
*   **Pregnancy and Breastfeeding**: They are considered first-line agents for the conservative treatment of **GERD** during pregnancy and breastfeeding.

### Dosages
| Drug | Formulation & Route | Dosage |
| :--- | :--- | :--- |
| **Aluminum hydroxide** | Gel | 0.6–2.4 g |
| **Magnesium hydroxide** | Oral | 0.4–1.0 g |

### Important **[[Drug Interactions]]**
**Antacids**, particularly those containing **aluminum hydroxide** or **magnesium hydroxide**, can interfere with the absorption and efficacy of several other medications:
*   **[[Proton Pump Inhibitors]]** (**PPIs**): **PPIs** require an acidic environment for their activation. **Antacids** reduce **gastric acidity** and can therefore reduce the efficacy of **PPIs**.
*   **[[Sucralfate]]**: **Sucralfate** is activated by acid. The use of **antacids** within 30 minutes of a dose of **sucralfate** should be avoided.
*   **[[Fluroquinolones|Fluoroquinolones]]**: **Aluminum antacids** and **magnesium antacids** interfere with the absorption of **fluoroquinolone** antibiotics.
*   **[[Mycophenolate Mofetil]]**: Co-administration leads to decreased absorption of this immunosuppressant. They should not be administered simultaneously.
*   **[[Clofazimine]]**: The bioavailability of **clofazimine** is decreased by 30% when taken with **antacids**.

> **Mnemonic to remember Antacid Interactions:**
> **M**y **P**oor **S**tomach **C**an't **F**unction
> *   **M** = **Mycophenolate Mofetil**
> *   **P** = **Proton Pump Inhibitors**
> *   **S** = **Sucralfate**
> *   **C** = **Clofazimine**
> *   **F** = **Fluoroquinolones**

> [!warning] Diagram Alert
> Flowchart illustrating the neutralization of gastric acid by weak bases (antacids), resulting in the protection of gastric mucosa and rapid symptomatic relief vs long-term mucosal healing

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
