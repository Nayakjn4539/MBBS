---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1071
---

# Ketoconazole

### Classification and Overview
Ketoconazole is a synthetic, broad-spectrum antifungal agent belonging to the imidazole subclass of azole antifungals. While historically used as a prominent systemic drug, **oral ketoconazole is rarely used today** due to its high risk of severe [[Alcohol Toxicity|hepatotoxicity]], [[adrenal insufficiency]], and extensive adverse drug interactions. It is now predominantly utilized in topical formulations.

### Mechanism of Action
Like all azole antifungals, ketoconazole primarily exerts a **fungistatic** effect by disrupting the fungal cell membrane.
*   It inhibits the fungal enzyme 14-alpha-demethylase (a cytochrome P450 enzyme).
*   This enzyme is responsible for the conversion of lanosterol to [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]].
*   Depletion of ergosterol alters the fluidity and permeability of the [[cell membrane]], leading to the accumulation of toxic intermediate sterols and ultimately halting fungal growth.

> [!warning] Diagram Alert
> Flowchart showing the ergosterol synthesis pathway, highlighting the conversion of squalene to lanosterol, and lanosterol to ergosterol, with an inhibitory block by azoles at the 14-alpha-demethylase step.

### Routes of Administration
*   **Topical:** Available as 0.5% cream, foam, gel, and shampoo.
*   **Oral:** Use is highly restricted and generally avoided for fungal infections due to its dangerous safety profile compared to newer triazole antifungals (e.g., [[fluconazole]], [[itraconazole]]).

### Therapeutic Uses
#### 1. Topical Uses (Primary Indication)
Topical preparations are highly effective and safe for treating superficial mycoses:
*   Dermatophytosis ([[Tinea corporis]], [[Tinea cruris]], [[Tinea pedis]])
*   [[Tinea versicolor]] (caused by *[[Malassezia furfur]]*)
*   [[Seborrheic dermatitis]]
*   Oropharyngeal candidiasis and vulvovaginal candidiasis

#### 2. Systemic Uses (Obsolete/Rare)
*   Historically used for deeply invasive systemic mycoses, but now completely superseded by safer triazoles unless no other alternatives exist. 

### Adverse Effects
Ketoconazole is notorious for its severe adverse effect profile when administered systemically.

| System | Adverse Effects | Mechanism / Clinical Note |
| :--- | :--- | :--- |
| **Hepatic** | Severe liver injury, hepatitis | Can lead to fatal hepatic failure. Liver enzymes must be monitored closely if used systemically. |
| **Endocrine** | Adrenal insufficiency, [[gynecomastia]], impotence, decreased libido, menstrual irregularities | Lacks selectivity for fungal CYP450; potently inhibits mammalian [[steroidogenesis]] (blocks synthesis of [[cortisol]] and [[testosterone]]). |
| **Local (Topical)** | [[Acute Eczematous Dermatitis\|Contact dermatitis]], vulvar irritation, local [[edema]] | Occurs at the site of topical application; generally mild. |

### Drug Interactions
Ketoconazole is a potent inhibitor of human hepatic microsomal enzymes, particularly the CYP3A4 isoenzyme. This leads to dangerous, sometimes fatal, elevations in the plasma concentrations of co-administered drugs.

| Co-administered Drug | Consequence of Interaction with Ketoconazole |
| :--- | :--- |
| **Terfenadine / Astemizole** | High risk of fatal [[Ventricular Arrythmias#Ventricular Arrhythmias\|ventricular arrhythmias]] (e.g., Torsades de pointes). |
| **Warfarin** | Increased risk of severe bleeding. |
| **[[Cyclosporine]]** | Potentiates nephrotoxicity by increasing cyclosporine levels. |
| **[[Phenytoin]]** | Can precipitate severe phenytoin toxicity. |
| **[[Sulfonylureas]]** | Induces severe [[Hypoglycemia in neonate\|hypoglycemia]]. |

### Mnemonic
To easily remember the defining features and problems associated with this drug, use the mnemonic **KETO**:
*   **K** - **K**ills fungi by blocking 14-alpha-demethylase
*   **E** - **E**ndocrine disruption (gynecomastia, adrenal insufficiency)
*   **T** - **T**oxic to the liver (Severe hepatotoxicity)
*   **O** - **O**verwhelming drug interactions (Potent CYP450 inhibitor)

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
