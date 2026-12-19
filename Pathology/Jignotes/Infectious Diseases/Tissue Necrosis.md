---
status: pending
tags: []
subject: Pathology
topic: Infectious Diseases
up: 260
---

# Tissue Necrosis

### Tissue Necrosis in Infectious Diseases

Tissue necrosis is a major histological pattern of tissue reaction in various infections. While many infectious agents evoke prominent inflammatory infiltrates (like [[suppurative inflammation]] or [[granulomatous inflammation]]), certain microbes cause such rapid and severe tissue destruction that [[Tissue Necrosis|necrosis]] becomes the dominant feature, sometimes with surprisingly little cellular exudate. 

This severe tissue damage is typically driven by the secretion of powerful bacterial toxins, direct cytopathic effects of viruses, or vascular invasion leading to ischemic necrosis.

#### 1. Toxin-Mediated Bacterial Necrosis
Certain bacteria secrete potent [[Mechanisms of Bacterial Injury#Exotoxins|exotoxins]] that rapidly destroy host tissues.

*   **[[Clostridium perfringens]]**:
    *   This anaerobic bacterium thrives in hypoxic environments and secretes 14 different toxins.
    *   The most critical is alpha-toxin, a phospholipase that degrades lecithin in cell membranes.
    *   This leads to rapid destruction of red blood cells, [[platelets]], and muscle cells, culminating in severe myonecrosis and gangrenous necrosis.
*   **[[Corynebacterium diphtheriae]]**:
    *   Secretes a powerful diphtheria toxin (an A-B toxin) that ADP-ribosylates elongation factor-2 (EF-2), completely blocking host cell protein synthesis and leading to cell death.
    *   This causes severe epithelial necrosis in the [[nasopharynx]], [[oropharynx]], [[larynx]], or [[trachea]].
    *   The resulting necrotic debris, accompanied by a dense fibrinosuppurative exudate, coagulates to form a tough, dirty gray-to-black pseudomembrane.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of alpha-toxin causing cell membrane degradation and subsequent myonecrosis

#### 2. Parasitic Necrosis
Parasites can cause extensive tissue lysis through the release of potent enzymes, often outpacing the host's inflammatory response.

*   **[[Entamoeba histolytica]]**:
    *   This protozoan parasite causes extensive tissue destruction characterized by liquefactive necrosis.
    *   A defining morphologic feature of this infection is the presence of *very little* inflammatory infiltrate relative to the amount of tissue destruction.
    *   Clinical manifestations classically include colonic ulcers (often described as flask-shaped) and liver abscesses.

#### 3. Viral-Induced Necrosis
Some viruses induce widespread and severe necrosis of host cells, which is usually accompanied by a robust [[Termination of Acute Inflammatory Response|inflammatory response]].

*   **[[Herpes Simplex Virus]] (HSV)**:
    *   Can cause total destruction of the temporal lobes of the brain.
    *   Presents as a fatal, necrotizing HSV encephalitis accompanied by inflammation.
*   **[[Viral Hepatitis B and C\|Hepatitis B Virus]] (HBV)**:
    *   Capable of causing widespread and severe hepatocellular necrosis leading to total destruction of the liver parenchyma in fulminant cases.

#### 4. Angioinvasive Fungal Necrosis
Opportunistic fungi often cause secondary necrosis by invading blood vessels, compromising local blood supply.

*   **Mucormycetes (Mucormycosis) and [[Aspergillus]]**:
    *   These molds have a high propensity to invade arterial walls.
    *   Vascular invasion induces [[thrombosis]], which leads to distal ischemic necrosis and cerebral infarctions or hemorrhagic pulmonary infarctions.

> [!warning] Diagram Alert
> Microscopic drawing showing fungal hyphae invading a blood vessel wall with subsequent luminal thrombosis and surrounding tissue infarction

#### 5. Immune-Mediated Caseous Necrosis
In some infections, the necrosis is a direct byproduct of the host's robust immune response aimed at containing the pathogen.

*   **[[Mycobacterium tuberculosis]]**:
    *   Elicits a strong T cell–mediated immunity resulting in granulomatous inflammation.
    *   In the center of the tuberculous granuloma (tubercle), a specific type of necrosis called caseous necrosis develops.
    *   Grossly, it appears as soft, friable, yellow-white "cheeselike" debris.
    *   Microscopically, it is a structureless collection of fragmented cells and amorphous granular debris.

---

### Mnemonic for Organisms Causing Massive Tissue Necrosis

To remember the classic pathogens where tissue necrosis is a dominant or defining feature, remember the word **CHEF**:
*   **C** - **Clostridium perfringens** & **Corynebacterium diphtheriae** (Toxin-driven necrosis)
*   **H** - **Herpes Simplex Virus** & **Hepatitis B Virus** (Viral cytopathic necrosis)
*   **E** - **Entamoeba histolytica** (Parasitic liquefactive necrosis without inflammation)
*   **F** - **Fungi** (Angioinvasive molds like Mucor causing ischemic necrosis)

---

### Summary Table of Infectious Tissue Necrosis

| Organism | Type of Necrosis | Key Mechanism | Affected Organs/Lesions |
| :--- | :--- | :--- | :--- |
| **Clostridium perfringens** | Gangrenous necrosis / Myonecrosis | Secretion of alpha-toxin (phospholipase) | Deep soft tissue, muscles |
| **Corynebacterium diphtheriae** | Epithelial necrosis | Diphtheria toxin inhibits protein synthesis | Respiratory tract (pseudomembrane) |
| **Entamoeba histolytica** | Liquefactive necrosis | Parasitic enzymatic lysis with absent inflammation | Colon (ulcers), Liver (abscesses) |
| **Herpes Simplex Virus** | Lytic necrosis | Viral replication and cell lysis | Temporal lobes of the brain |
| **Hepatitis B Virus** | Hepatocellular necrosis | Severe viral cytopathic and immune injury | Liver |
| **Mucormycetes** | Ischemic necrosis | Direct vascular invasion and thrombosis | Nasal sinuses, orbit, brain, [[Anantomical development of lungs\|lungs]] |
| **Mycobacterium tuberculosis** | Caseous necrosis | T-cell mediated [[hypersensitivity]] | Lungs, [[lymph nodes]], systemic |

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
