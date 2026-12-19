---
status: pending
tags: []
subject: Pathology
topic: Infectious Diseases
up: 252
---

# Immune Evasion Mechanisms by Microbes

### Mechanisms of Immune Evasion by Microbes

Microorganisms employ a diverse array of structural and biochemical strategies to bypass, suppress, or manipulate the host immune system. Understanding these mechanisms is crucial for comprehending the pathogenesis of various infectious diseases.

#### 1. Antigenic Variation
By continuously altering their surface antigens, certain pathogens render the host's existing humoral immunity (antibodies) obsolete.
*   **[[Trypanosoma brucei]]**: The causative agent of [[Trypanosomiasis-African Sleeping Sickness|African sleeping sickness]] periodically switches its variant surface glycoprotein (VSG). The host produces antibodies against one VSG clone, but a new clone expressing a different VSG emerges, causing recurrent waves of parasitemia and fever.
*   **[[Malaria\|Plasmodium falciparum]]**: Alters its surface antigens during its life cycle inside [[Red Cells|erythrocytes]] to avoid immune recognition.
*   **Streptococcus pneumoniae and Rhinoviruses**: Evade complete eradication at the population level by possessing a vast diversity of distinct capsular serotypes. 

#### 2. Resistance to Antimicrobial Peptides
Host epithelial cells and leukocytes produce cationic antimicrobial peptides (like defensins) that normally insert into and form pores in microbial membranes.
Pathogens like **[[Staphylococcus aureus]]**, **[[Shigella]]** species, and **[[Candida Albicans|Candida]]** species resist these peptides by:
*   Changing their net surface charge and membrane hydrophobicity to prevent peptide insertion.
*   Secreting specific proteins that bind and inactivate or degrade the peptides.
*   Utilizing efflux pumps to export the toxic peptides out of the microbial cell.

#### 3. Resistance to Phagocytosis
Several virulent bacteria secrete factors or possess structural components that prevent engulfment by [[Leukocyte Classification#Neutrophils|neutrophils]] and [[macrophages]].
*   **Polysaccharide capsule**: Acts as a physical barrier that masks surface antigens and prevents opsonization and phagocytosis. 
    *   *Mnemonic for common encapsulated bacteria*: **SHiN** (**S**treptococcus pneumoniae, **H**aemophilus influenzae, **N**eisseria meningitidis).
*   **Protein A**: Expressed on the surface of *S. aureus*, this protein actively binds the Fc portion of host [[IgG#Immunoglobulin G|immunoglobulin G]] (IgG). By doing so, it competitively blocks the antibody from binding to the Fc receptors on phagocytes, effectively neutralizing opsonization.

#### 4. Intracellular Survival (Resistance to Intracellular Killing)
Once ingested by phagocytes, certain microbes have evolved sophisticated mechanisms to survive and replicate within the hostile intracellular environment.
*   **Inhibition of phagosome-lysosome fusion**: **[[Mycobacterium tuberculosis]]** blocks the fusion of the lysosome with the phagosome, allowing the bacilli to proliferate unchecked within the macrophage.
*   **Escape into the cytoplasm**: **[[Listeria monocytogenes]]** secretes a pore-forming protein called listeriolysin O and two phospholipases that degrade the phagosome membrane. The bacteria escape into the protective cytosol and then commandeer the host's actin cytoskeleton to spread directly to neighboring cells. **[[Trypanosoma cruzi]]** also escapes the acidic phagolysosome to reproduce as amastigotes in the cytoplasm.
*   **Survival within the phagolysosome**: Some protozoa, like **[[Leishmaniasis|Leishmania]]**, thrive in the acidic environment of the mature phagolysosome by expressing specialized proton pumps and enzymes.

> [!warning] Diagram Alert
> Flowchart detailing the three main mechanisms of intracellular survival in macrophages: phagosome-lysosome fusion block, phagosome escape, and resistance to lysosomal enzymes

#### 5. Evasion of the Complement System
Microbes can directly inhibit or degrade components of the complement cascade to avoid direct lysis and opsonization.
*   **[[Neisseria meningitidis]]**: Its thick capsule inhibits complement-mediated opsonization and the assembly of the membrane attack complex (MAC). This makes host complement defense critical; patients with late complement deficiencies (C5-C9) are highly susceptible to meningococcal infections.
*   **Trypanosoma cruzi**: Expresses specific complement regulatory proteins on its surface that inhibit complement activation.

#### 6. Evasion of T-Cell Recognition (MHC Manipulation)
To escape the adaptive immune system, certain viruses downregulate or manipulate the [[major histocompatibility complex]] (MHC) required for antigen presentation.
*   **Evasion of CD8+ cytotoxic T lymphocytes (CTLs)**: Oncogenic DNA Virus such as **[[Herpes simplex virus]] (HSV)**, **[[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (CMV)**, and **[[Epstein-Barr virus]] (EBV)** bind to or alter the localization of MHC class I proteins, preventing the presentation of viral peptides to CTLs.
*   **Evasion of CD4+ helper T cells**: Several herpesviruses directly target MHC class II molecules for rapid degradation.

#### 7. Viral Latency and Immune Decoys
Viruses can "hide" from the immune system by entering a state where little to no viral protein is produced, avoiding detection altogether.
*   **Viral latency**: **Herpes simplex virus** travels up axons and establishes latent infections within the nuclei of sensory neurons. Only latency-associated viral RNA transcripts (LATs) are produced, with no highly immunogenic viral proteins synthesized.
*   **Decoy Receptors**: HSVs elude humoral defenses by producing "decoy" receptors that bind the Fc domain of immunoglobulins and secrete inhibitors of complement.

#### Summary of Pathogens and Evasion Mechanisms

| **Microbe / Pathogen** | **Specific Immune Evasion Mechanism** |
| :--- | :--- |
| **Trypanosoma brucei** | Constant switching of variant surface glycoprotein (VSG). |
| **Streptococcus pneumoniae** | Possesses a slippery polysaccharide capsule hindering phagocytosis. |
| **Staphylococcus aureus** | Expresses Protein A which binds IgG Fc domain; resists antimicrobial peptides. |
| **Mycobacterium tuberculosis** | Blocks phagosome-lysosome fusion within macrophages. |
| **Listeria monocytogenes** | Secretes listeriolysin O to escape the phagosome into the cytosol. |
| **Herpes simplex virus** | Establishes latency in sensory neurons; alters MHC class I proteins. |
| **Neisseria meningitidis** | Capsule inhibits the membrane attack complex and opsonization. |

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
