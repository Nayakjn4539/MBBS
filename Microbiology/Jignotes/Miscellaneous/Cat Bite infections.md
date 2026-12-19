---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 641
---

# Cat Bite infections

### Major Pathogens Associated with Cat Bites

Animal bites, particularly from cats, carry a high risk of infection due to the specific oral flora of the animal and the anatomical nature of the injury. The extreme sharpness of feline teeth creates enormous pressure at the point of puncture, allowing bacteria to be inoculated deep into tissues, including the periosteum and joint spaces. 

#### 1. Pasteurella multocida
Pasteurella multocida is the most common and clinically significant microorganism isolated from human wounds inflicted by cat bites or scratches. 

*   **Microbiology:** It is a small, non-motile, Gram-negative coccobacillus. It frequently exhibits a characteristic bipolar staining pattern (resembling a safety pin).
*   **Clinical Presentation:**
    *   Infections are characterized by the rapid onset of acute local inflammation, erythema, swelling, and intense pain, typically developing within 24 hours (often within just a few hours) of the bite.
    *   The infected puncture wounds often begin to drain a purulent or serosanguineous exudate within 1 to 2 days.
    *   Systemic symptoms like low-grade fever and regional lymphadenopathy are common.
*   **Complications:** Because cat teeth penetrate deeply, the infection often spreads to deeper structures causing [[Cellulitis]], Lymphangitis, [[Infections Of Bone\|Osteomyelitis]], and [[Septic arthritis]]. In rare or immunocompromised cases, it can lead to Bacteremia, [[Acute Bacterial Meningitis|Meningitis]], or chronic respiratory infections. 
*   **Laboratory Diagnosis:** Can be cultured on blood agar, forming small, translucent, nonhemolytic colonies. 
*   **Treatment:** 
    *   Initial management requires thorough wound cleansing, irrigation, and surgical debridement of necrotic tissue. 
    *   [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]] is the drug of choice for deep-seated infections. Alternatively, Amoxicillin-clavulanate or [[Doxycycline]] (in penicillin-allergic patients) can be used.

#### 2. [[Bartonella henselae]]
While traditionally associated with cat scratches, Bartonella henselae is also frequently transmitted via cat bites. 

*   **Microbiology:** Fastidious, slow-growing, Gram-negative bacilli.
*   **Clinical Presentation in Immunocompetent Hosts:** Causes Cat-scratch disease. It presents initially as small abscesses or a papule at the site of the bite/scratch, followed weeks later by fever and localized, painful regional lymphadenopathy.
*   **Clinical Presentation in Immunocompromised Hosts (e.g., AIDS):** Causes severe angioproliferative disorders such as Bacillary angiomatosis (affecting skin and visceral blood vessels) and Bacillary peliosis (involving the liver and spleen). 
*   **Treatment:** Often self-limiting in healthy individuals. For severe or systemic disease, [[Rifampin]] combined with Doxycycline or [[Azithromycin]] are the primary antimicrobial agents used.

#### 3. [[Rabies virus]]
Domestic cats, especially in developing countries, constitute an important reservoir for the Rabies virus. 

*   **Pathogenesis:** The virus is inoculated into the bite wound via infected saliva. It replicates locally and then travels via retrograde transport within peripheral sensory neurons to the central nervous system.
*   **Clinical Presentation:** The incubation period is highly variable (1 to 8 weeks). Symptoms progress from abnormal sensation at the bite site to fatal [[Rabies|encephalitis]], characterized by hallucinations, seizures, paralysis, coma, and hydrophobia (painful pharyngeal spasms when swallowing liquids). 
*   **Management:** Once clinical symptoms manifest, rabies is almost universally fatal. Immediate post-exposure prophylaxis (PEP) is required following a suspicious cat bite:
    *   Thorough wound washing with soap and water. Bite wounds should generally not be sutured immediately to prevent trapping the virus/bacteria in deep tissues.
    *   Passive immunization with Antirabies immunoglobulin infiltrated around the wound.
    *   Active immunization using the Human diploid cell vaccine (HDCV).

---

### Comparative Summary of Major Cat Bite Pathogens

| **Pathogen** | **Microbiology** | **Primary Disease Manifestation** | **Drug of Choice / Prevention** |
| :--- | :--- | :--- | :--- |
| **Pasteurella multocida** | Gram-negative coccobacillus (bipolar staining) | Rapid-onset Cellulitis, Osteomyelitis, Septic arthritis | Penicillin or Amoxicillin-clavulanate |
| **Bartonella henselae** | Gram-negative bacillus | Cat-scratch disease, Bacillary angiomatosis | Azithromycin, Rifampin + Doxycycline |
| **Rabies virus** | Enveloped, bullet-shaped RNA virus | Fatal Encephalitis, Hydrophobia | Wound washing + Antirabies immunoglobulin + Vaccine |

> [!warning] Diagram Alert
> Flowchart detailing the clinical management of a cat bite, starting from immediate wound irrigation and evaluation for rabies prophylaxis, branching into empiric antibiotic therapy targeting Pasteurella multocida, and monitoring for deep tissue complications like septic arthritis

### Mnemonic for Cat Bite Pathogens

To remember the primary infectious agents transmitted by cats, remember: **CATS P**repare **B**ad **R**ashes!
*   **P** = **P**asteurella multocida (Rapid soft tissue infections)
*   **B** = **B**artonella henselae (Cat-scratch disease)
*   **R** = **R**abies virus (Fatal encephalitis)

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
