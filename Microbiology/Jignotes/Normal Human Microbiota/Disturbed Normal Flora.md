---
status: pending
tags: []
subject: Microbiology
topic: Normal Human Microbiota
up: 324
---

# Disturbed Normal Flora

### Pathogenesis of Disturbed Normal Flora (Dysbiosis)

The human microbiome exists in a delicate balance. When this balance is disrupted, previously harmless or beneficial normal flora (also known as commensals) can become pathogenic. The clinical problems associated with disturbed indigenous microbiota typically arise through specific mechanisms:

*   **Loss of Competitive Inhibition (Overgrowth):** Normal flora provide a massive physical and nutritional competition against potential pathogens. When broad-spectrum antibiotics deplete the populations of harmless competitors, naturally resistant potential pathogens gain a competitive advantage and proliferate rapidly.
*   **Displacement to Abnormal Sites:** Microorganisms that are benign in their native anatomical habitat can cause severe endogenous infections if introduced into normally sterile body sites (e.g., the bloodstream, peritoneal cavity, or [[central nervous system]]).
*   **Immunosuppression:** In an immunocompromised host (e.g., patients with [[AIDS]], those on [[Topical and Systemic Corticosteroids|corticosteroids]], or receiving [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]]), the immune system can no longer keep the resident flora in check, leading to [[AIDS#Opportunistic Infections|opportunistic infections]].
*   **Carcinogenic Conversion:** Some harmless enteric bacteria possess enzymes that can convert ingested food substances into carcinogenic derivatives within the colon.
*   **Bacterial Synergism and Drug Resistance:** Members of the normal flora can produce enzymes (like beta-lactamases) that protect themselves and nearby invading pathogens from antibiotics. They can also transfer drug resistance plasmids to other susceptible pathogenic bacteria.

**Mnemonic for Harmful Effects of Normal Flora:**
Remember the acronym **DICE**:
**D** - **D**isplacement to abnormal sites
**I** - **I**mmunocompromised host overgrowth
**C** - **C**ompetitive advantage lost (antibiotic use)
**E** - **E**nzymatic carcinogenic conversion / **E**nzyme-mediated drug resistance

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of antibiotic-induced clostridium difficile overgrowth leading to pseudomembranous colitis

### Clinical Syndromes Arising from Disturbed Flora

| Source of Flora | Microorganism | Precipitating Event / Mechanism | Resulting Clinical Disease |
| :--- | :--- | :--- | :--- |
| **Gastrointestinal tract** | *[[Clostridium difficile]]* | Depletion of normal bowel flora via antibiotic therapy (e.g., [[clindamycin]]) | Severe colitis / [[Pseudomembranous colitis]] |
| **Skin** | *Staphylococcus epidermidis* | Displacement into the bloodstream via intravenous catheters or prosthetic implants | Bacterial endocarditis, catheter-associated infections |
| **Oral cavity** | *[[Alpha-hemolytic Streptococci#Viridans Streptococci\|Viridans streptococci]]* (e.g., *Streptococcus mutans*) | Dental surgery displacing flora into the bloodstream | [[Infective endocarditis]] (especially on damaged/prosthetic heart valves) |
| **Vagina / Oral cavity / Intestines** | *[[Candida albicans]]* | Elimination of competing bacterial flora by antibacterial antibiotics | [[Candidiasis-Oral\|Oral candidiasis]] (thrush), Vulvovaginal candidiasis, [[Systemic candidiasis]] |
| **Gastrointestinal tract** | *[[Escherichia coli]]*, *[[Klebsiella]]*, *Proteus* | Displacement from the colon into the [[urethra]] or [[Peritoneal Fluid\|abdominal cavity]] | Urinary tract infection (UTI), [[Peritonitis]] |
| **Gastrointestinal tract** | Enteric bacteria with bacterial sulfatases | Enzymatic conversion of artificial sweeteners (e.g., cyclamate) | Forms cyclohexamine (a bladder carcinogen) |

### Restoration and Management of Normal Flora

When the [[normal microbial flora]] is disturbed, particularly by antimicrobial therapy, specific interventions can help restore the ecological balance:

1.  **[[Probiotics]]:** Administration of live commensal microorganisms (such as *Lactobacillus* or *Bifidobacterium* species) that survive the passage through the stomach and temporarily colonize the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. They help suppress the growth of pathogenic bacteria, promote mucosal barrier function, and restore normal microbial balance.
2.  **Prebiotics:** Dietary non-digestible fibers that stimulate the growth and metabolic activity of beneficial commensal bacteria already present in the colon.
3.  **Rational Antibiotic Use:** Utilizing targeted, narrow-spectrum antibiotics rather than broad-spectrum antibiotics prevents the mass eradication of harmless competitors, thereby averting the overgrowth of resilient pathogens like *Clostridium difficile*.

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
