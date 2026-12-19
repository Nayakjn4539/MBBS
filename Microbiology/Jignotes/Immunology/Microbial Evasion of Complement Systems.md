---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 366
---

# Microbial Evasion of Complement Systems

The [[complement system]] is a crucial component of [[innate immunity]] responsible for microbial killing (via the membrane attack complex), opsonization, and inflammation. To survive within the host, various pathogens have evolved highly sophisticated mechanisms to evade or inactivate these protective complement pathways. 

> [!warning] Diagram Alert
> flowchart showing the different microbial evasion strategies acting on various steps of the complement cascade

#### 1. Structural and Physical Barriers
Many microorganisms build structural shields that prevent complement components, especially the membrane attack complex (MAC), from reaching and damaging their cell membranes.

*   **Polysaccharide Capsule:** The presence of a thick capsule hides bacterial surface antigens and physically prevents the insertion of the MAC into the bacterial cell membrane. 
    *   *Classic Examples:* Streptococcus pneumoniae (Pneumococcus), [[Neisseria meningitidis]] (Meningococcus), and [[Haemophilus influenzae]].
*   **Thick Peptidoglycan:** Found prominently in gram-positive bacteria, this massive, cross-linked layer acts as a robust physical barrier that naturally aborts MAC insertion.
*   **Long O-antigen:** In gram-negative bacteria, the elongated O-antigen portion of the cell wall lipopolysaccharide (LPS) acts as a physical spacer. It keeps the MAC activation at a safe distance from the fragile outer membrane, preventing cell lysis.
    *   *Classic Examples:* [[Escherichia coli]] and [[Enteric Fever|Salmonella]].

#### 2. Enzymatic Degradation of Complement
Certain pathogens secrete enzymes that actively destroy complement proteins, effectively neutralizing their biological effects and halting the immune cascade.

*   **Elastase:** Secreted by bacteria like [[Pseudomonas aeruginosa]], elastase specifically degrades anaphylatoxins (such as C3a and C5a), thereby blunting the host's inflammatory response and reducing leukocyte recruitment.
*   **Surface Proteases:** [[Yersinia pestis]] utilizes the Pla protease (plasminogen activator) to degrade host complement proteins, assisting in systemic bacterial dissemination.

#### 3. Hijacking and Inactivation via Surface Proteins
Pathogens can express specific surface proteins that bind to complement regulatory proteins or directly inactivate complement components, thereby preventing opsonization and subsequent [[Phagocytosis|phagocytosis]].

*   **M protein:** Produced by [[Streptococcus pyogenes]], this surface protein binds to Factor H (a normal host complement regulator). This binding leads to the rapid degradation of C3b, halting the alternative complement pathway and preventing opsonization.
*   **Ail protein and YadA:** Found in Yersinia species (such as Yersinia enterocolitica and Yersinia pseudotuberculosis), both the Ail protein (attachment and invasion locus) and Yersinia adhesin A (YadA) directly inactivate complement components to protect the bacteria from immune clearance.

#### 4. Viral Evasion Strategies
Viruses also deploy specific proteins to interfere with the complement cascade, preventing viral neutralization and lysis.

*   **Vaccinia complement control protein (VCP):** Produced by the [[Poxviruses#Vaccinia Virus|vaccinia virus]] to mimic host complement regulatory proteins and effectively shut down complement activation.
*   **Glycoprotein C:** Expressed by the [[herpes simplex virus]] (HSV), this glycoprotein binds directly to C3b, inhibiting its critical function in the amplification of the complement cascade.

### Summary of Microbial Evasion Mechanisms

| Evasion Strategy | Mechanism of Action | Characteristic Pathogens |
| :--- | :--- | :--- |
| **Capsule** | Prevents membrane attack complex (MAC) insertion | Streptococcus pneumoniae, Neisseria meningitidis, Haemophilus influenzae |
| **Thick peptidoglycan** | Physically blocks MAC insertion | Most gram-positive bacteria |
| **Long O-antigen of LPS** | Keeps MAC complex far from the outer membrane | Escherichia coli, Salmonella |
| **Elastase** | Degrades anaphylatoxins | Pseudomonas aeruginosa |
| **Pla protease** | Degrades complement proteins | Yersinia pestis |
| **M protein** | Binds Factor H to degrade C3b | Streptococcus pyogenes |
| **Ail protein / YadA** | Inactivates complement components | Yersinia species |
| **VCP** | Viral complement control | Vaccinia virus |
| **Glycoprotein C** | Binds and inactivates C3b | Herpes simplex virus |

*Mnemonic to remember the major encapsulated organisms that evade MAC insertion:*
**"P-M-H"** -> **P**rotects **M**y **H**ome!
*   **P**neumococcus
*   **M**eningococcus
*   **H**aemophilus influenzae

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
