---
status: pending
tags: []
subject: Community medicine - kpark
topic: Chronic Non-Communicable Diseases
up: 215
---
# RHEUMATIC FEVER (RF) AND RHEUMATIC HEART DISEASE (RHD)
Rheumatic Heart Disease (RHD) is a crippling chronic heart condition resulting from acute Rheumatic Fever (RF), which is initiated by a prior throat infection with **Group A beta-hemolytic streptococci**. 

#### Epidemiological Determinants
*   **Agent Factors:** Group A beta-hemolytic streptococci (specifically M type 5 has the highest *rheumatogenic potential*). *Coxsackie B4 virus* is also suggested as a conditioning agent. 
*   **Host Factors:** 
    *   *Age:* Typically a disease of childhood and adolescence (5–15 years).
    *   *Sex:* Both sexes are affected equally, but the prognosis is worse and the disease is more severe in females.
    *   *Immunity:* The *toxic-immunological hypothesis* suggests an autoimmune cross-reaction between streptococcal antigens and host tissues.
*   **Environmental Factors:** <u>Poverty, overcrowding, poor housing, and inadequate health services</u> are strongly linked to the disease, making it a "social disease". 
*   **Transmission:** Droplet infection leading to streptococcal pharyngitis (sore throat). 

#### Clinical Picture & Diagnosis 
Diagnosis of RF is made using the **Revised Jones Criteria (2015)**. A positive diagnosis requires evidence of a preceding streptococcal infection along with **2 Major criteria OR 1 Major + 2 Minor criteria**.

**Mnemonic to remember Major Criteria: JONES**
*   **J** – **J**oints (Migratory Polyarthritis - involves large joints like knees, ankles, elbows)
*   **O** – Heart shape (Carditis - occurs in 60-70% cases; manifests as tachycardia, murmurs, and first-degree AV block)
*   **N** – **N**odules (Subcutaneous, painless, and firm)
*   **E** – **E**rythema marginatum (Faintly reddish, non-itching rash on the trunk)
*   **S** – **S**ydenham's Chorea (Purposeless, jerky movements, more common in females)

*Minor Criteria:* Fever, Polyarthralgia, elevated acute phase reactants (ESR, CRP), and prolonged PR interval on ECG.
*Essential Criteria:* Evidence of recent streptococcal infection (Elevated ASO titer, positive throat culture).

> [!warning] Diagram Alert
> Flowchart illustrating the natural history of Rheumatic Fever starting from Group A Streptococcal sore throat, progressing to acute Rheumatic Fever, and culminating in chronic Rheumatic Heart Disease, with clear markings indicating where Primary and Secondary prevention modalities are applied.

---

### PREVENTION OF RHEUMATIC HEART DISEASE

#### 1. Primary Prevention
The primary aim is to **prevent the first attack of Rheumatic Fever** by promptly identifying and treating the antecedent streptococcal pharyngitis (sore throat). 

*   **Target Group:** High-risk groups, primarily school-age children (5–15 years).
*   **Modality:** 
    *   Ideally, a throat swab culture should be done, but practically, clinically suspected streptococcal sore throats are treated empirically.
    *   *Drug of Choice:* A single intramuscular (IM) injection of **Benzathine benzylpenicillin**. 
        *   Adults: 1.2 million units.
        *   Children: 600,000 units.
    *   *Oral Alternative:* Penicillin V or G for 10 days (least expensive method).
    *   *Penicillin Allergy:* Erythromycin, Azithromycin, or 1st generation cephalosporins.

#### 2. Secondary Prevention
Secondary prevention is the cornerstone of RHD management in developing nations. It is defined as the continuous administration of specific antibiotics to patients who have had a previous attack of RF or documented RHD, to **prevent colonization/infection of the upper respiratory tract and recurrent attacks of RF**. Every subsequent attack of RF exponentially increases the risk of permanent cardiac damage.

*   **Modality:**
    *   *Drug of Choice:* **Benzathine benzylpenicillin** via deep IM injection every 3 to 4 weeks.
    *   *Dose:* 1.2 million units (adults & >30 kg) and 600,000 units (children & <30 kg).
    *   *Penicillin Allergy:* Oral Sulfadiazine or Erythromycin.

##### Guidelines for Duration of Secondary Prophylaxis

| Clinical Category | Recommended Duration of Prophylaxis |
| :--- | :--- |
| **RF without carditis** | For 5 years after the last attack OR until 18-21 years of age (*whichever is longer*). |
| **RF with mild carditis** *(Healed carditis/Mild mitral regurgitation)* | For 10 years after the last attack OR at least until 25 years of age (*whichever is longer*). |
| **Severe valvular disease or Post-valve surgery cases** | Lifelong continuous treatment. |

#### 3. Primordial & Tertiary Prevention
*   **Primordial Prevention:** Focuses on improving socio-economic and living conditions. Preventing overcrowding, improving housing standards, and providing health education to parents and children regarding sore throats breaks the poverty-disease cycle.
*   **Tertiary Prevention:** Focuses on disability limitation and rehabilitation for established RHD patients. Modalities include balloon mitral valvuloplasty, surgical mitral commissurotomy, or valve replacement.

---

**🌟 Clinical Relevance:** 
*Why is Secondary Prevention preferred over Primary Prevention in India?*
While primary prevention is theoretically simple, it is practically challenging because thousands of sore throat cases must be screened and treated to prevent a single case of RHD. Many infections are mild or asymptomatic and are never brought to a doctor's attention. Due to these immense logistical and financial constraints, Public Health programs heavily emphasize **Secondary Prevention** (penicillin prophylaxis every 3 weeks) for identified cases, as it is highly feasible, inexpensive, and cost-effective.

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
