---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 908
---

# Trimethoprim

Trimethoprim is a synthetic, broad-spectrum antibacterial agent and a potent folate antagonist that is chemically related to the antimalarial drug [[pyrimethamine]]. It is frequently used both as a standalone therapy and in synergistic combination with [[sulfonamides]] to treat a variety of bacterial and protozoal infections. 

#### Mechanism of Action
Trimethoprim exerts its antimicrobial effect by interfering with the synthesis of tetrahydrofolic acid, an essential precursor for bacterial [[DNA Replication|DNA synthesis]] and protein synthesis. 

*   **Enzyme Inhibition:** It structurally resembles the pteridine moiety of [[Folic Acid|folic acid]] and acts as a reversible, competitive inhibitor of the bacterial enzyme dihydrofolate reductase (DHFR). 
*   **Selective Toxicity:** The drug is highly selective; bacterial dihydrofolate reductase is many thousands of times more sensitive to inhibition by trimethoprim than the mammalian equivalent of the enzyme. 
*   **Synergistic Action:** It is commonly co-administered with [[sulfamethoxazole]] (a combination known as [[cotrimoxazole]]). While sulfamethoxazole inhibits the earlier enzyme dihydropteroate synthase, trimethoprim inhibits the subsequent step mediated by DHFR. This sequential blockade of the same bacterial metabolic pathway produces a synergistic bactericidal effect.

> [!warning] Diagram Alert
> Flowchart illustrating the bacterial folate synthesis pathway, showing para-aminobenzoic acid conversion blocked by sulfamethoxazole at dihydropteroate synthase, and the subsequent conversion of dihydrofolic acid to tetrahydrofolic acid blocked by trimethoprim at dihydrofolate reductase

#### Pharmacokinetics
The pharmacokinetic profile of trimethoprim makes it highly suitable for treating systemic, genitourinary, and central nervous system infections. 

*   **Absorption:** Trimethoprim is rapidly and well absorbed following oral administration.
*   **Distribution:** It is widely distributed into body tissues and fluids, efficiently penetrating the [[cerebrospinal fluid]] (CSF). Because it is a weak base, it undergoes ion trapping in relatively acidic environments, achieving higher therapeutic concentrations in prostatic fluid and vaginal fluid compared to plasma.
*   **Metabolism:** A small portion of the drug undergoes O-demethylation in the liver. 
*   **Excretion:** Between 60% and 80% of the drug is excreted unchanged by the kidneys. Because of its weak basic nature, its elimination is pH-dependent; renal excretion significantly increases with decreasing urinary pH (acidic urine). 

**Key Pharmacokinetic Parameters of Trimethoprim**
| Parameter | Value |
| :--- | :--- |
| **Oral Bioavailability** | > 63% |
| **Plasma Protein Binding** | 37 ± 5% |
| **Volume of Distribution (Vd)** | 1.6 ± 0.2 L/kg |
| **Elimination Half-life (t½)** | 10 ± 2 hours |
| **Clearance** | 1.9 ± 0.3 mL/min/kg |
| **Urinary Excretion (Unchanged)** | 63 ± 10% |
| **Time to Peak Concentration** | ~ 2 hours |

#### Antimicrobial Spectrum and Clinical Uses
Trimethoprim is active against a wide variety of microorganisms, including most common bacterial pathogens and certain protozoa. 

*   **Standalone Therapy:** Highly effective for uncomplicated [[Treatment of Urinary Tract Infections|urinary tract infections]] (UTIs) due to its exceptional concentration in the urine and prostatic fluid.
*   **Combination Therapy (Cotrimoxazole):** Extensively used for respiratory, urinary, and gastrointestinal infections. It is the treatment of choice for Pneumocystis jirovecii pneumonia (formerly *P. carinii*), [[toxoplasmosis]], and nocardiasis. 

#### Adverse Effects
The adverse effect profile of trimethoprim largely stems from its interference with human folate metabolism at high doses or in susceptible populations, as well as its renal effects.

*   **Hematologic Toxicity:** It can induce the effects of folic acid deficiency, resulting in [[megaloblastic anemia]], [[leukopenia]], and granulocytopenia. Patients who are pregnant or have nutrient-poor diets are at the highest risk. 
    *   *Clinical Pearl:* These blood disorders can be reversed or prevented by the simultaneous administration of folinic acid (also known as leucovorin). Folinic acid bypasses the DHFR blockade in human cells but is unable to enter bacterial cells, selectively rescuing the host's bone marrow without compromising the antimicrobial efficacy.
*   **Electrolyte Imbalances:** Trimethoprim acts as a sodium channel blocker in the distal nephron, exhibiting a potassium-sparing effect similar to the diuretic amiloride. This can cause severe [[hyperkalemia]], especially at higher doses or when co-administered with other potassium-raising medications, such as [[ACE Inhibitors|angiotensin-converting enzyme inhibitors]] (ACE inhibitors) or angiotensin receptor blockers (ARBs).

#### Helpful Mnemonics

**"TMP" for Trimethoprim's Adverse Effects:**
*   **T**reats **M**arrow **P**oorly (Causes megaloblastic anemia, leukopenia, and granulocytopenia)
*   **T**rimethoprim **M**akes **P**otassium elevate (Causes hyperkalemia)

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
