---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 642
---

# Human Bite Infections

### Pathogenesis of Human Bite Infections
*   **Mechanism of Injury:** Infections typically occur via direct occlusion (a true bite) or, more commonly, through a **clenched-fist injury** (often termed a "fight bite"), where a fist strikes a tooth, driving oral flora deep into the joint space or extensor tendons.
*   **Microbial Inoculation:** The injury introduces the highly diverse **[[normal microbial flora]]** of the human mouth—a mix of aerobic and anaerobic organisms—into the subcutaneous tissues, deep fascia, or synovial spaces.

### Common Etiological Agents
Human bite infections are classically **polymicrobial infections**, involving a synergistic mix of bacteria from the biter's oral cavity and the victim's skin. 

*   **Gram-Negative Bacilli:**
    *   **Eikenella corrodens**: A fastidious, gram-negative rod belonging to the **HACEK group**. It is a hallmark pathogen highly associated with human bite wounds.
*   **Gram-Positive Cocci:**
    *   **[[Staphylococcus aureus]]**: Found on the skin and in the oropharynx; a very common cause of suppuration and deep tissue abscesses.
    *   **Streptococcus species**: Particularly the **[[Alpha-hemolytic Streptococci#Viridans Streptococci|Viridans streptococci]]** group (such as *Streptococcus mutans* and *Streptococcus sanguinis*), which are abundant in oral plaque and saliva.
*   **Anaerobic Organisms:**
    *   **[[Gram Negative Bacilli infections#Bacteroides species|Bacteroides species]]**
    *   **Prevotella species** (e.g., *Prevotella melaninogenica*)
    *   **Fusobacterium species** 
    *   **Peptostreptococcus**

*Mnemonic for Human Bite Pathogens:*
**"EAT S**ome **S**kin**"**
**E**ikenella corrodens
**A**naerobes (*Bacteroides*, *Fusobacterium*, *Prevotella*)
**T**reponemes (oral spirochetes, occasionally)
**S**taphylococcus aureus
**S**treptococcus (Viridans group)

### Transmission of Bloodborne Viruses
A severe human bite that draws blood carries the added risk of transmitting major **bloodborne pathogens** present in saliva mixed with blood:
*   **Hepatitis B virus** (HBV)
*   **[[Hepatitis C|Hepatitis C virus]]** (HCV)
*   **[[Human immunodeficiency virus]]** (HIV)

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of a clenched-fist injury leading from initial tooth penetration to deep space polymicrobial infection and subsequent septic arthritis

### Clinical Manifestations
*   **[[Cellulitis]]**: Acute inflammation of the subcutaneous tissue, presenting with erythema, warmth, edema, and significant pain at the bite site.
*   **Purulent discharge**: Foul-smelling pus is highly suggestive of the presence of **anaerobic bacteria**.
*   **[[Septic arthritis]]**: Particularly common in hand injuries (e.g., metacarpophalangeal joints) due to clenched-fist trauma driving bacteria directly into the joint capsule.
*   **Infections Of Bone**: Deep-seated bone infection that can develop if the bite deeply penetrates tissue or if treatment is delayed.
*   **Abscess** formation requiring incision and drainage.

### Laboratory Diagnosis
1.  **Specimen Collection:**
    *   Aspirates of pus from deep within the wound or deep tissue swabs are preferred (superficial swabbing often just yields skin contaminants).
    *   **Blood cultures** should be obtained if systemic signs of **[[Sepsis|septicemia]]** are present.
2.  **Microscopy:**
    *   A **Gram stain** of exudates typically reveals a mixed picture: gram-positive cocci in clusters or chains alongside pleomorphic gram-negative rods and gram-negative coccobacilli.
3.  **Culture:**
    *   Samples must be cultured on enriched media (e.g., **blood agar**, **chocolate agar**) and incubated both aerobically (with 5-10% CO2 for fastidious organisms) and anaerobically.
    *   Special anaerobic transport media (such as **Robertson's cooked meat broth** or thioglycollate broth) should be used to ensure the survival of oxygen-sensitive anaerobes.
4.  **Viral Serology:**
    *   Baseline serological testing of both the biter (if available) and the victim for HIV, Hepatitis B (**[[Hepatitis B|HBsAg]]**), and Hepatitis C (**anti-HCV antibodies**).

### Management and Treatment
*(Note: Certain detailed clinical algorithms for prophylaxis and exact empirical regimens outlined below integrate standard medical expertise with the provided source material and should be independently verified in clinical practice.)*

| Management Strategy | Interventions and Details |
| :--- | :--- |
| **Wound Care** | Copious irrigation with sterile saline and thorough debridement of necrotic tissue. Bite wounds are typically left open (healing by secondary intention) to prevent anaerobic conditions and abscess formation. |
| **Antibiotic Therapy** | **[[Ampicillin]]** is specifically indicated as the drug of choice for *Eikenella corrodens*. Empirical therapy often utilizes a combination of a beta-lactam and a **beta-lactamase inhibitor** (e.g., **Amoxicillin-clavulanate**) to provide comprehensive coverage against *E. corrodens*, MSSA, Streptococci, and beta-lactamase producing anaerobes. |
| **Tetanus Prophylaxis** | Administer a **Tetanus toxoid** booster if the patient's immunization history is incomplete or out-of-date. Add **Tetanus immune globulin** if the wound is severe and the patient is completely unimmunized. |
| **Viral Prophylaxis** | Initiate **[[Measles containing vaccine#Post-Exposure Prophylaxis\|Post-exposure prophylaxis]]** (PEP) for HIV if the biter is known to be HIV positive. Administer **Hepatitis B immunoglobulin** (HBIG) and the **[[Hepatitis B vaccine]]** to unvaccinated victims. |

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
