---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 396
---

# Name water soluble vitamins and write about the

### Water-Soluble Vitamins

Water-soluble vitamins cannot be stored in large amounts in the body (except B12) and are excreted in urine, meaning they must be continually supplied through the diet. They are broadly classified into the **B-complex group** and **Vitamin C**. 

**Table: List of Water-Soluble Vitamins**

| Vitamin Type | Chemical Name |
| :--- | :--- |
| **Vitamin B1** | Thiamine |
| **Vitamin B2** | Riboflavin |
| **Vitamin B3** | Niacin / Nicotinic Acid |
| **Vitamin B5** | Pantothenic Acid |
| **Vitamin B6** | Pyridoxine / Pyridoxal |
| **Vitamin B7** | Biotin |
| **Vitamin B9** | Folic Acid / Folate |
| **Vitamin B12** | Cyanocobalamin |
| **Vitamin C** | Ascorbic Acid |

> 💡 **Funny Mnemonic to remember B-Complex Vitamins:** 
> "*<u>T</u>all <u>R</u>omeos <u>N</u>ever <u>P</u>lay <u>P</u>ing-pong <u>B</u>efore <u>F</u>lirting <u>C</u>asually*"
> (**T**hiamine, **R**iboflavin, **N**iacin, **P**antothenic acid, **P**yridoxine, **B**iotin, **F**olic acid, **C**yanocobalamin).
> 
> *For water-soluble vitamins in general:* "**W**ater the **B**ig **C**arrots" (Water-soluble = Vitamins **B** and **C**).

---

### Deficiency Manifestations of Thiamine (Vitamin B1)

**Pathophysiological Basis:**
Thiamine is essential for carbohydrate metabolism. Its active form, thiamine pyrophosphate (TPP), acts as a coenzyme in the oxidative decarboxylation of pyruvic acid. In its absence, carbohydrate breakdown is incomplete, leading to the **accumulation of pyruvic and lactic acids** in tissues and body fluids. Because nervous tissue is almost entirely dependent upon carbohydrates for its energy needs, thiamine deficiency predominantly damages the peripheral nerves and brain. 

The clinical manifestations of thiamine deficiency are primarily classified into two main syndromes: **Beriberi** and **Wernicke's Encephalopathy**. 

#### 1. Beriberi
Beriberi is classically seen in populations subsisting mainly on highly polished/milled white rice. It occurs in three main forms:

*   **Dry Beriberi (Neurological Form):**
    *   Characterized by severe nerve involvement, specifically *peripheral neuritis*. 
    *   Patients present with muscle wasting, numbness, loss of reflexes, and difficulty walking.
*   **Wet Beriberi (Cardiovascular Form):**
    *   Characterized by heart involvement (cardiac beriberi).
    *   Presents with generalized edema, palpitations, vasodilation, and potentially fatal high-output heart failure. 
*   **Infantile Beriberi:**
    *   Seen in infants between **2 and 4 months of age**.
    *   It typically occurs in breast-fed babies whose mothers are thiamine-deficient. The mother herself may frequently exhibit signs of peripheral neuropathy.
    *   Presents with sudden onset of crying, vomiting, tachycardia, and convulsions. 

> [!warning] Diagram Alert
> Flowchart differentiating the three types of Beriberi (Dry, Wet, and Infantile) with their core clinical features and target demographic

#### 2. Wernicke's Encephalopathy (and Korsakoff Psychosis)
This is a severe, acute neurological manifestation of thiamine deficiency. 
*   **Target Population:** It is most frequently seen in **chronic alcoholics**, but can also occasionally occur in people undergoing prolonged fasting or starvation.
*   **Clinical Triad:** It is classically characterized by:
    1.  *Ophthalmoplegia* (paralysis of eye muscles).
    2.  *Ataxia* (loss of body movements and coordination).
    3.  *Mental deterioration* (confusion, apathy, and memory loss—which transitions into Korsakoff psychosis).
    *   *Note:* It is also accompanied by polyneuritis.

> 💡 **Mnemonic to remember Wernicke's Encephalopathy triad:** 
> "**OAM**" - **O**phthalmoplegia, **A**taxia, **M**ental deterioration.
> *(Think: "<u>O</u>ld <u>A</u>lcoholics <u>M</u>iss their memory")*

---

### 🏥 Clinical Relevance & Prevention
*   **Prophylactic Administration:** Thiamine supplements should be given prophylactically to vulnerable groups, particularly individuals on regular hemodialysis, patients with persistent vomiting, prolonged gastric aspiration, or those on long fasts. 
*   **Dietary Modification:** The disease can be eliminated by advising the community to stop alcohol abuse and consume well-balanced diets featuring thiamine-rich foods, such as parboiled and under-milled rice (instead of polished rice).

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
