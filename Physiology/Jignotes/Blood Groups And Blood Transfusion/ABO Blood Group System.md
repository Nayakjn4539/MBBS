---
status: pending
tags: []
subject: Physiology
topic: Blood Groups And Blood Transfusion
up: 445
Date: 2026-09-18
Time: 19:13
video link:
---

# ABO Blood Group System

The [[ABO Blood Group System|ABO system]] is the most clinically important blood group system in [[Transfusion#Transfusion Medicine|transfusion medicine]], first described in 1901 by Karl Landsteiner. It is based on the presence or absence of highly antigenic surface structures on the [[ABO Blood Group System\|erythrocyte membrane]]. 

#### Landsteiner's Law
The physiological basis of [[blood grouping]] relies on the presence of antigens and their corresponding [[antibodies]]. 
*   **Rule 1:** If a specific blood group antigen is present on the surface of a red blood cell, the corresponding [[antibody]] must be absent in the plasma.
*   **Rule 2:** If a specific blood group antigen is absent on the surface of a red blood cell, the corresponding antibody may be present in the plasma. 

*Mnemonic:* **"You only build weapons (antibodies) against the enemies (antigens) you don't already live with!"**

#### Agglutinogens ([[Blood Group Antigens]])
Agglutinogens are the surface antigens that can trigger an immune response resulting in the clumping or agglutination of red blood cells. 
*   **Location:** Primarily found on the red cell membrane, but also present in the [[salivary glands]], testes, [[Anantomical development of lungs|lungs]], kidneys, and [[pancreas]]. 
*   **Secretion:** They are secreted in minute quantities in saliva, pancreatic secretion, and [[seminal fluid]]. Individuals who secrete these substances are termed secretors, while those who do not are nonsecretors.
*   **Development:** They first appear at the 6th week of intrauterine life with their concentration reaching a significant level at puberty and peaking between 15-17 years of age.
*   **Subtypes:** The A antigen has two notable subtypes, A1 antigen and A2 antigen, dividing the A blood group into A1 and A2, and the AB blood group into A1B and A2B.

> [!warning] Diagram Alert
> Flowchart demonstrating the synthesis of A and B antigens from the basic precursor via the H antigen

##### Role of the H Antigen
The formation of A and B antigens depends on a precursor known as the H antigen. 
*   The **H gene** (FUT1) codes for fucose transferase, an enzyme that adds a terminal fucose to a basic precursor substance to form the H antigen.
*   **Type A blood:** Expresses a transferase that adds a terminal N-acetylgalactosamine to the H antigen. 
*   **Type B blood:** Expresses a transferase that adds a terminal [[galactose]] to the H antigen.
*   **Type O blood:** Lacks both transferases; the H antigen persists unchanged on the surface.

*Mnemonic for terminal sugars:* **A** is for **A**cetyl (N-acetylgalactosamine), **B** is for **B**asic Galactose.

##### Bombay Blood Group (Phenotype Oh)
Discovered in 1952, individuals with the Bombay blood group lack the H gene. 
*   They cannot convert the basic precursor substance into the H antigen.
*   Consequently, they fail to form both A and B antigens, mimicking Type O blood in routine testing.
*   However, their serum contains anti-A antibodies, anti-B antibodies, and **anti-H antibodies**. 
*   They can only safely receive a [[Cross Matching and Principles of Blood Transfusion|blood transfusion]] from another individual with the Bombay blood group.

#### Agglutinins (Blood Group Antibodies)
Agglutinins are the naturally occurring antibodies found in the plasma. 
*   In the ABO system, the two primary types are **anti-A** ($\alpha$) and **anti-B** ($\beta$).
*   The $\alpha$ agglutinin is further subdivided into $\alpha$ proper and $\alpha 1$.

#### Characteristics of ABO Blood Types

| Blood Type | Agglutinogen (on RBC) | Agglutinin (in Plasma) | Approximate Frequency (%) | Can Receive From |
| :--- | :--- | :--- | :--- | :--- |
| **Type A** | Antigen A | Anti-B | 41% | A, O |
| **Type B** | Antigen B | Anti-A | 10% | B, O |
| **Type AB** | Antigen A & B | None | 4% | A, B, AB, O (Universal Recipient) |
| **Type O** | Neither A nor B | Anti-A & Anti-B | 45% | O only (Universal Donor) |

*(Data derived from US population statistics)*

#### Inheritance of the ABO System
The A and B antigens are inherited as Mendelian dominants. The genetic locus for the ABO blood group has three alleles: $I^A$, $I^B$, and $I^O$ (often represented as A, B, and O).

*   **Genotype vs. Phenotype:**
    *   **Phenotype A:** Can result from genotypes **AA** (homozygous) or **AO** (heterozygous).
    *   **Phenotype B:** Can result from genotypes **BB** (homozygous) or **BO** (heterozygous).
    *   **Phenotype AB:** Results from genotype **AB** (codominance).
    *   **Phenotype O:** Results only from genotype **OO** (homozygous recessive).

> [!warning] Diagram Alert
> Punnett square showing the possible blood group inheritances from a Type AO mother and a Type BO father

##### Clinical Application: Disputed Paternity
The knowledge of blood group inheritance is medicolegally useful in cases of disputed paternity. While a child's blood group can prove that a specific man *cannot* be the father (exclusion), it can never definitively confirm that a specific man *is* the father, because the matching blood group gene is shared by many other individuals in the population.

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
