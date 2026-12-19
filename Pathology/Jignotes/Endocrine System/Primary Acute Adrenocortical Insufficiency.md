---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 896
---

# Primary Acute Adrenocortical Insufficiency

Primary acute adrenocortical insufficiency is a catastrophic and life-threatening medical emergency characterized by a sudden, severe loss of function in the [[adrenal cortex]]. It results in an abrupt drop in life-sustaining hormones (primarily glucocorticoids and mineralocorticoids) and rapidly leads to a state of profound shock. 

### Etiology and Major Causes
The sudden loss of adrenocortical function typically occurs in one of three major clinical scenarios:
1. **Massive Adrenal Hemorrhage:** Bilateral destruction of the [[Adrenal Glands - Anatomy and Physiology|adrenal glands]] by acute hemorrhage, most classically seen in [[Waterhouse-Friderichsen syndrome]].
2. **Stress Crisis in Chronic Adrenal Insufficiency:** A patient with underlying Addison disease (chronic insufficiency) faces an acute stressor (such as a severe infection, trauma, or surgery) that demands a sudden increase in corticosteroid output which the damaged glands cannot produce.
3. **Rapid Steroid Withdrawal:** Sudden discontinuation of long-term exogenous corticosteroid therapy in a patient whose endogenous hypothalamic-pituitary-adrenal axis has been suppressed.

---

### Waterhouse-Friderichsen Syndrome (WFS)

Waterhouse-Friderichsen syndrome is the prototypic and most catastrophic cause of primary acute adrenocortical insufficiency. While it can affect any age group, it is particularly common in children. 

#### Causative Organisms
The syndrome usually follows an overwhelming bacterial infection and severe [[Sepsis|septicemia]]. The classic associated organisms include:
*   *[[Neisseria meningitidis]]* (most classic and prominent cause)
*   *Streptococcus pneumoniae*
*   *[[Pseudomonas Aeruginosa|Pseudomonas]]* species
*   *[[Haemophilus influenzae]]*
*   *Staphylococcus* species

> **Mnemonic for WFS Bugs:** 
> **N**ever **S**top **P**reventing **H**emorrhagic **S**hock!
> **N**eisseria, **S**taph/Strep, **P**seudomonas, **H**aemophilus, **S**hock!

#### Pathogenesis
The abrupt clinical course is driven by a massive systemic inflammatory response and vascular collapse:
1. **Vascular Injury:** Overwhelming bacteremia leads to the direct bacterial seeding of the small blood vessels in the adrenal glands. 
2. **Endothelial Damage:** This triggers an endotoxin-induced or hypersensitivity-mediated [[vasculitis]].
3. **Coagulopathy:** Massive endothelial injury activates the coagulation cascade, leading to disseminated intravascular coagulation (DIC).
4. **Adrenal Destruction:** Microvascular thrombosis and vascular rupture result in massive bilateral adrenal hemorrhage and hemorrhagic necrosis. 

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of waterhouse-friderichsen syndrome starting from bacterial infection leading to dic and ending in massive bilateral adrenal hemorrhage

---

### Morphology 

#### Gross Pathology
*   The adrenal glands are massively enlarged and entirely transformed into swollen sacs of blood. 
*   The normal yellow-orange architecture of the adrenal cortex and the grey-white [[adrenal medulla]] are completely obliterated by dark red-purple hemorrhage.

#### Microscopic Pathology
*   Massive hemorrhagic necrosis begins focal in the inner cortex but rapidly spreads to involve the entire adrenal gland. 
*   Widespread microthrombi are visible within the small vessels and capillaries due to the underlying disseminated intravascular coagulation.
*   The cortical cells undergo complete coagulative necrosis obscured by red blood cell extravasation.

---

### Clinical Features

The clinical presentation of primary acute adrenocortical insufficiency is abrupt and rapidly fatal if not recognized early. 

*   **Cardiovascular Collapse:** Rapidly progressing [[Postural Hypotension|hypotension]] leading to intractable [[shock]].
*   **Coagulopathy Manifestations:** Widespread [[Hemorrhagic Disorders|purpura]], petechiae, and ecchymoses on the skin resulting from disseminated intravascular coagulation.
*   **Systemic Symptoms:** High fever, vomiting, abdominal pain, and mental status changes ranging from confusion to coma.

### Summary of Pathological Features

| Feature Category | Pathological/Clinical Finding |
| :--- | :--- |
| **Primary Mechanism** | Endotoxin-mediated vasculitis and disseminated intravascular coagulation |
| **Classic Gross Appearance** | Adrenal glands converted to swollen "sacs of blood" |
| **Microscopic Hallmark** | Pan-cortical hemorrhagic necrosis with microthrombi |
| **Dermatological Sign** | Widespread purpura and petechial rash |
| **Cardiovascular Sign** | Rapidly progressing hypotension and shock |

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
