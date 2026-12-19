---
status: pending
tags: []
subject: Pharmacology
topic: Aminoglycoside Antibiotics
up: 986
---

# Paromomycin

## Overview
Paromomycin is a broad-spectrum aminoglycoside antibiotic with significant antiprotozoal activity. Unlike most other [[aminoglycosides]], which are primarily used for aerobic gram-negative bacterial infections, paromomycin is uniquely tailored for the treatment of parasitic infections, notably [[amebiasis]] and [[leishmaniasis]].

## Mechanism of Action
*   **Bacterial/Protozoal Targeting:** Similar to other aminoglycoside antibiotics, it binds to the 30S ribosomal subunit in susceptible organisms, leading to the inhibition of bacterial protein synthesis and the creation of defective, non-functional proteins.
*   **Direct Amoebicidal Effect:** Exerts a direct amoebicidal action on the trophozoites of *[[Entamoeba histolytica]]* located in the intestinal lumen by causing direct membrane damage and inhibiting synthesis pathways.

## Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Absorption** | Very poorly absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]] (< 1%) after oral administration, allowing it to remain highly concentrated in the gut lumen. |
| **Distribution** | Confined largely to the intestines when taken orally. For systemic action (e.g., treating deep tissue infections), it must be given parenterally via intramuscular injection or intravenous infusion. |
| **Metabolism & Excretion** | When given orally, nearly 100% of the drug is excreted unchanged in the feces. Parenteral doses are excreted primarily via [[renal anatomy and Physiology#Glomerular Filtration\|glomerular filtration]] by the kidneys. |

## Clinical Indications
### 1. Amebiasis (Intestinal and Extra-intestinal)
Paromomycin is a highly effective luminal amebicide. It is considered the drug of choice for gut lumen eradication due to its high efficacy and the severe side effects associated with older luminal alternatives like 8-hydroxyquinolones.
*   **Asymptomatic Carriers (Cyst Passers):** Used as monotherapy to eradicate *Entamoeba histolytica* cysts from the gastrointestinal tract.
*   **Amoebic Colitis and [[Amoebic Liver Abscess]]:** Always used sequentially **after** or concurrently with a tissue amebicide (such as [[Metronidazole]] or [[Tinidazole]]). While the tissue amebicide clears the systemic and deep tissue infection, oral paromomycin is subsequently administered to eradicate the surviving luminal cysts and prevent clinical relapse.

> [!warning] Diagram Alert
> Flowchart demonstrating the sequential treatment of symptomatic amebiasis starting with tissue amebicides like metronidazole followed by luminal amebicides like paromomycin to ensure complete disease eradication

### 2. Leishmaniasis
*   **[[Visceral Leishmaniasis]] (Kala-azar):** Approved as a parenteral formulation (intramuscular injection). It is highly effective for cases resistant to [[Sodium Stibogluconate]] (SSG). The [[World Health Organization#World Health Organization|World Health Organization]] recommends a 21-day intramuscular course (11 mg/kg/day) as a highly efficacious (95% cure rate) and cost-effective alternative to [[Miltefosine]] or [[Amphotericin|Liposomal Amphotericin B]].
*   **[[Cutaneous Leishmaniasis]]:** Administered topically as a 15% ointment (often combined with [[Gentamicin]]) applied directly to the sore twice daily for 20 days.

### 3. Other Protozoal Infections
*   Used as an alternative, localized therapy for [[Giardiasis]] (especially useful in pregnancy, where systemic drugs might be contraindicated) and Cryptosporidiosis.

## Adverse Effects
*   **Oral Administration:** Generally well-tolerated because the drug remains localized in the gut. Side effects are primarily gastrointestinal, including nausea, abdominal cramps, epigastric pain, and [[Bile Salts|steatorrhea]] (fatty diarrhea).
*   **Parenteral Administration (IM):** Carries the classic risks of systemic aminoglycoside toxicity.
    *   **Nephrotoxicity:** Reversible kidney dysfunction characterized by a rise in serum creatinine.
    *   **[[Ototoxicity]]:** Vestibular and cochlear damage, leading to hearing loss or balance issues (though comparatively less common than with [[neomycin]] or [[streptomycin]]).
    *   **Local reactions:** Pain, stiffness, and inflammation at the injection site.

## Easy-to-Remember Mnemonic
Use the word **"PARO"** to remember the key features of **Paromomycin**:
*   **P** - **P**arasites (Active against protozoa like *Entamoeba histolytica* and *Leishmania*)
*   **A** - **A**mebiasis (Excellent luminal agent, kills cysts in the gut)
*   **R** - **R**emains in the gut (Extremely poor oral absorption)
*   **O** - **O**totoxicity and Nephrotoxicity (The major risks if given systemically/IM for Kala-azar)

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
