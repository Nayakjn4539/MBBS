---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 424
---

# Catheter related Blood stream infection

# Catheter-Related Bloodstream Infection (CRBSI) / Central Line-Associated Bloodstream Infection (CLABSI)

## Definition and Epidemiology
*   **Central Line-Associated Bloodstream Infection** (CLABSI) is a severe form of **Hospital Acquired Infection** (HAI), constituting approximately 13% of all nosocomial infections.
*   It is one of the four key parameters actively monitored in **[[HAI surveillance]]** by the **[[Hospital Infection Control Committee]]** (HICC).
*   These infections are associated with the use of **intravenous catheters**, specifically central venous lines, leading to continuous **bacteremia** or **[[Sepsis|septicemia]]**.

## Causative Agents
The microorganisms most commonly implicated in catheter infections belong to the resident skin flora, environmental pathogens, and multidrug-resistant hospital strains.

| Category | Major Organisms | Key Pathogenic Features |
|---|---|---|
| **Gram-Positive Cocci** | *Staphylococcus epidermidis* | Most common cause; Coagulase-negative; readily produces a protective **biofilm**. |
| | *[[Staphylococcus aureus]]* | Highly virulent; frequently involves **Methicillin-resistant Staphylococcus aureus** (MRSA). |
| | *Enterococcus faecalis* and *Enterococcus faecium* | Often **multidrug resistant organisms** (e.g., **Vancomycin-resistant enterococci**); frequent in intensive care units. |
| **Gram-Negative Rods** | *[[Pseudomonas aeruginosa]]* | Associated with immunocompromised hosts; capable of contaminating wet hospital environments and IV fluids. |
| | *Klebsiella pneumoniae*, *[[Escherichia coli]]*, *[[Gram Negative Bacilli infections#Acinetobacter baumannii\|Acinetobacter baumannii]]* | Often hospital-acquired; significant resistance to standard antibiotics. |
| **Fungi** | *[[Candida albicans]]* | Commonly seen in patients with long **intravenous catheters** receiving broad-spectrum antibiotics. |

## Pathogenesis
1. **Introduction of Flora:** Normal resident skin flora (such as *Staphylococcus epidermidis*) is pushed into the sterile subcutaneous tissue and bloodstream during the insertion of **intravenous catheters** or through "skin popping". 
2. **Biofilm Formation:** Organisms attach to the plastic surface of the catheter and elaborate an extracellular **polysaccharide intercellular adhesin** (often called "slime").
3. **Evasion of Host Defenses:** The **biofilm** shields the bacteria from **polymorphonuclear leukocytes** (PMNs) and impedes the penetration of **antimicrobial agents**.
4. **Dissemination:** Bacteria replicate within this protective matrix and continuously shed into the **bloodstream**, potentially seeding distant sterile sites and causing conditions like **[[infective endocarditis]]**.

> [!warning] Diagram Alert
> flowchart showing the sequence from skin flora displacement during catheter insertion to catheter colonization, biofilm formation, and subsequent hematogenous dissemination

## Risk Factors
*   Prolonged duration of **catheterization**.
*   Breaches in **aseptic techniques** during insertion or daily maintenance.
*   Underlying **[[immunosuppression]]** (e.g., cancer patients, neutropenia).
*   Use of **broad-spectrum antibiotics**, which suppresses normal flora and allows overgrowth of resistant organisms and *Candida* species.
*   Parenteral nutrition administration.

## Hospital Infection Control and Prevention
To control and prevent CLABSI, healthcare facilities implement a strict, evidence-based protocol known as the **Central Line Bundle**. 

*Mnemonic for CLABSI Prevention Bundle:*
**CHAMP**
*   **C** - **Chlorhexidine** skin antisepsis (used to prepare the skin prior to insertion).
*   **H** - **[[Hand hygiene]]** (washing hands or using **alcohol-based hand rub** before touching the line).
*   **A** - **A**ssess daily for line necessity (promptly remove catheters that are no longer required).
*   **M** - **M**aximal sterile barrier precautions (use of full-body drapes, sterile **surgical gowns**, **masks**, and **[[gloves]]**).
*   **P** - **P**roper site selection (avoiding the femoral vein in adults to minimize contamination from fecal/genitourinary flora).

## Laboratory Diagnosis
*   **Methods for detection of bacteraemia**: The gold standard. Blood is collected via venipuncture and directly from the catheter into specialized **blood culture bottles**. If the blood drawn from the catheter grows the same organism significantly faster than the peripherally drawn blood, it strongly indicates a **catheter-related infection**.
*   **Catheter Tip Culture**: Upon removal, the distal segment of the catheter is sent to the laboratory for semi-quantitative culture. 
*   **Gram Stain**: Used to evaluate purulent material or exudate present at the catheter insertion site for a rapid presumptive diagnosis.

## Treatment
*   **Catheter Management**: The primary step is the removal or exchange of the infected **intravenous catheter**, which is almost always mandatory for infections caused by *Staphylococcus aureus*, *Pseudomonas aeruginosa*, and *Candida* species.
*   **Empiric Therapy**: Initiated immediately after drawing cultures.
    *   **[[Vancomycin]]** or **[[Teicoplanin]]** is administered to cover **[[Staphylococcal infections|MRSA]]** and **Methicillin-resistant Staphylococcus epidermidis** (MRSE).
    *   An antipseudomonal agent (e.g., **Ceftazidime**, **Cefepime**, or **Piperacillin-tazobactam**) is added for critically ill or immunocompromised patients.
*   **Definitive Therapy**: Tailored specifically based on the results of **antimicrobial susceptibility testing**.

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
