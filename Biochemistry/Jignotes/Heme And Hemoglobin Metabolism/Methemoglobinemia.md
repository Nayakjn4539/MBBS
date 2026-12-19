---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 577
---
# Methemoglobinemia

**Definition and Biochemical Basis**
[[Methemoglobinemia|Methemoglobin]] is an abnormal derivative of [[hemoglobin]] in which the normal ferrous iron ($Fe^{2+}$) of the [[heme]] prosthetic group is oxidized to the ferric state ($Fe^{3+}$). This oxidation structural change renders the hemoglobin molecule entirely unable to bind or transport oxygen, leading to impaired oxygen delivery to the tissues. Under normal physiological conditions, methemoglobin makes up less than 1% (less than 0.5 g/dL) of the total circulating hemoglobin.

**Normal Methemoglobin Reduction Mechanisms**
To maintain physiological levels of methemoglobin, erythrocytes utilize highly specific reduction systems to constantly reconvert $Fe^{3+}$ back to $Fe^{2+}$:
*   **NADH-cytochrome b5 reductase (or NADH-methemoglobin reductase)**: This enzyme system is responsible for approximately 75% of the methemoglobin reducing activity in the red blood cell.
*   **NADPH-dependent methemoglobin reductase**: Accounts for roughly 20% of the reducing capacity. 
*   **[[Glutathione]] and Ascorbic acid (Vitamin C)**: Direct chemical reduction by these antioxidant compounds accounts for the remaining 5% of the reducing activity.

> [!warning] Diagram Alert
> Flowchart demonstrating the normal physiological pathways for the reduction of methemoglobin back to functional hemoglobin via NADH and NADPH dependent reductase systems

**Etiology and Classification**
Methemoglobinemia can be broadly classified into acquired (toxic) and congenital (inherited) forms. 

**1. Acquired (Toxic) Methemoglobinemia**
This is the most common form and is caused by exposure to exogenous oxidizing drugs, chemicals, or environmental toxins.
*   **Oxidizing Agents**: Common triggers include [[sulfonamides]], nitrates (often found in contaminated drinking water), nitrites, amyl nitrite, sodium nitroprusside, aniline dyes, [[acetaminophen]], phenacetin, and acetanilid.
*   **Environmental Exposures**: Inhalation of nitrogen dioxide (e.g., from carbon arcs) can also induce the condition.
*   **[[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD deficiency]] Susceptibility**: Patients with Glucose-6-phosphate dehydrogenase deficiency are uniquely susceptible to oxidant-induced methemoglobinemia. Because their red blood cells fail to produce adequate [[NADPH]], their secondary methemoglobin reduction system is severely compromised, allowing methemoglobin to accumulate rapidly upon exposure to small doses of oxidants.

**2. Congenital (Inherited) Methemoglobinemia**
*   **Enzyme Deficiency**: An autosomal recessive deficiency of NADH-cytochrome b5 reductase (or methemoglobin reductase) results in a steady accumulation of methemoglobin, often presenting with [[Cyanosis in newborn|cyanosis]] from birth.
*   **Hemoglobin M (HbM) Variants**: Rare dominant genetic mutations in the $\alpha$ or $\beta$ globin chains create abnormal hemoglobin that stabilizes iron in the ferric state and resists the action of methemoglobin reductase. All known carriers of HbM are heterozygotes. Characterized variants include:
    *   *HbM Boston*: The distal [[histidine]] (His58) in the $\alpha$-chain is replaced by [[tyrosine]].
    *   *HbM Iwate*: The proximal histidine (His87) in the $\alpha$-chain is replaced by tyrosine.
    *   *HbM Saskatoon*: The distal histidine (His63/92) in the $\beta$-chain is replaced by tyrosine.
    *   *HbM Hyde Park*: The proximal histidine (His92) in the $\beta$-chain is replaced by tyrosine.
    *   *HbM Milwaukee-1*: The valine (Val67) in the $\beta$-chain is replaced by [[glutamic acid]].

**Clinical Features**
The clinical presentation is directly related to the percentage of methemoglobin in the blood and the resulting degree of tissue hypoxia.
*   **Chocolate cyanosis**: The classic hallmark of the disease, presenting as a distinctive bluish-brown discoloration of the skin and mucous membranes.
*   **Brown Blood**: The blood drawn from these patients is distinctly dark or chocolate-brown.
*   **Neurological and Cardiovascular Symptoms**: Headache, anxiety, dyspnea, fatigue, tachycardia, and in severe cases, altered mental status, coma, or death.

**Toxicity Levels and Symptomatology**

| Concentration of Methemoglobin | Clinical Features |
| :--- | :--- |
| **10% to 20%** | Mild cyanosis |
| **20% to 40%** | Visible cyanosis, fatigue, and dyspnea with activity |
| **40% to 60%** | Severe cyanosis, severe cardiopulmonary symptoms, tachycardia, tachypnea, and central nervous system depression |
| **> 60%** | Ataxia, severe dyspnea, loss of consciousness, coma, and potentially death |

**Management and Treatment**
The primary goal of treatment is to artificially accelerate the reduction of $Fe^{3+}$ back to the oxygen-binding $Fe^{2+}$ state.
*   **Methylene blue**: The first-line intravenous antidote for symptomatic acquired methemoglobinemia. It acts as an artificial electron acceptor that dramatically activates NADPH-dependent methemoglobin reductase (also called diaphorase I) to reduce methemoglobin. *(Note: It requires NADPH to work, so its efficacy is limited in profound G6PD deficiency, where it may ironically induce further hemolysis. However, IV leukomethylene blue can sometimes substitute the needed NADPH).*
*   **Ascorbic acid (Vitamin C)**: Administered orally or intravenously, it acts directly as a reducing agent in the blood to help lower methemoglobin levels.
*   **Intravenous Glucose**: Can be administered alongside other therapies to support the cellular generation of reducing equivalents (NADH/NADPH) via glycolysis and the HMP shunt.

> **Mnemonic to remember Methemoglobinemia:**
> **M** - **M**edications (Nitrites, Sulfonamides, Local anesthetics)
> **E** - **E**nzyme deficiency (NADH-cytochrome b5 reductase)
> **T** - **T**yrosine substitution for histidine (Hemoglobin M)
> **H** - **H**ypoxia (due to $Fe^{3+}$ inability to bind $O_2$)
> **B** - **B**rown blood & **B**luish skin (Chocolate cyanosis)


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
