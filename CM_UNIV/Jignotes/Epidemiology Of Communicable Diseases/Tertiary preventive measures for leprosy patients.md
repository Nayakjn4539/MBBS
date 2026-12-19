---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 167
---

### Tertiary Preventive Measures for Leprosy Patients

Tertiary prevention in leprosy refers to interventions applied in the late pathogenesis phase, aimed at reducing or limiting impairments and disabilities, minimizing suffering, and promoting the patient's adjustment to irremediable conditions. Since approximately 25% of untreated leprosy patients develop anesthesia and deformities, tertiary prevention forms an integral pillar of the National Leprosy Eradication Programme (NLEP).

The core components of tertiary prevention in leprosy are broadly divided into **Disability Limitation** and **Rehabilitation**.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of nerve damage leading to secondary impairments: Nerve damage -> Loss of sweat/sensation/motor function -> Skin cracks/injury/weakness -> Ulcers/contractures -> Permanent Deformity (Hands, Feet, Eyes)

---

### 1. Disability Limitation

The objective is to halt the transition of the disease process from an impairment to a permanent handicap. Disability Prevention and Medical Rehabilitation (DPMR) services form the core of this approach.

*   **Self-Care Practices:** Patients are educated to take care of dry, denervated skin of palms and soles. This includes daily soaking, oiling, and scraping of hard skin to prevent cracks.
*   **Wound and Ulcer Management:** Prompt healing of wounds, trophic ulcers, and skin cracks on palms and soles using proper dressing materials, supportive medicines, and ulcer kits provided by the health system.
*   **Protective Equipment:** Prevention of injuries to anesthetic hands and feet by using protective gloves and **Microcellular Rubber (MCR) footwear**. 
*   **Eye Care:** Protection of eyes from exposure keratitis and corneal ulcers, especially in patients with lagophthalmos (inability to close eyelids).
*   **Physiotherapy and Splinting:** Prevention of joint stiffness and contractures in cases of paralytic deformities through graded exercises and corrective splints.
*   **Reconstructive Surgery (RCS):** Surgical correction of established deformities (e.g., claw hand, foot-drop, lagophthalmos). 
    *   *<u>Clinical Relevance</u>:* The Government of India provides an incentive welfare allowance of **Rs. 8,000 to Rs. 18,000** to leprosy-affected persons undergoing major reconstructive surgery to compensate for wage loss.

#### Table: Common Deformities in Leprosy Targeted by Disability Limitation
| **Region Affected** | **Specific Deformities and Manifestations** |
| :--- | :--- |
| **Face & Eyes** | Facies leonina (lion-like face), sagging face, loss of eyebrows (superciliary madarosis) and eyelashes, depressed/perforated nose, elongated ear lobules, lagophthalmos, corneal ulcers. |
| **Hands** | Claw hand, wrist-drop, trophic ulcers, absorption of digits, thumb-web contracture, swollen hand. |
| **Feet** | Plantar (trophic) ulcers, foot-drop, inversion of the foot, clawing of toes, absorption of toes, collapsed/swollen foot. |
| **Others** | Gynecomastia, perforation of the palate. |

---

### 2. Rehabilitation

The WHO defines rehabilitation as "the physical and mental restoration, as far as possible, of all treated patients to normal activity, so that they may be able to resume their place in the home, society, and industry". 

**Types of Rehabilitation:**
1.  **<u>M</u>edical Rehabilitation:** Restoration of physical and anatomical function (e.g., via reconstructive surgery and prosthetics).
2.  **<u>V</u>ocational Rehabilitation:** Restoration of the capacity to earn a livelihood (e.g., teaching safe new trades that do not injure anesthetic hands).
3.  **<u>S</u>ocial Rehabilitation:** Restoration of family and social relationships, aiding the patient's integration into the community and removing the social stigma.
4.  **<u>P</u>sychological Rehabilitation:** Restoration of personal dignity and confidence to counteract depression and feelings of worthlessness.

> **Mnemonic to remember the 4 pillars of Rehabilitation:** 
> **M**ake **V**ery **S**trong **P**rogress 
> (***M**edical, **V**ocational, **S**ocial, **P**sychological*)

**Community-Based Rehabilitation (CBR):**
Instead of isolating patients in leprosaria, CBR integrates rehabilitation within general community development. It is implemented through the combined efforts of people with disabilities, their families, and governmental/non-governmental services to ensure social inclusion and equalization of opportunities.

---

### 3. Social Support and Assistance

Chemotherapy (MDT) and surgery alone cannot solve the entirety of the leprosy problem. The economic and social problems of the patient and family must be actively identified and addressed.
*   **Financial and Material Help:** Supplying food grains, clothes, and assistance for travel to and from the clinic.
*   **Family Assistance:** Care of children, educational support, and job placement assistance.
*   **Self-Settled Colonies:** In India, free medical facilities, self-care training, and MCR footwear are routinely provided to affected persons residing in self-settled leprosy colonies through paramedical workers and NGOs.

*<u>Clinical Relevance</u>:* The approach to rehabilitation should always begin with **preventive rehabilitation** (preventing dehabilitation through early diagnosis and adequate MDT treatment) rather than waiting for crippling deformities to occur before taking action.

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
