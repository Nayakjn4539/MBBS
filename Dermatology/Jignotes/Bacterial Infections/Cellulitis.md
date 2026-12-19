---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 52
---

# Cellulitis

### Definition and Overview
Cellulitis is a deep, non-follicular pyoderma that involves the lower half of the dermis and the underlying subcutaneous tissue. It often coexists with [[erysipelas]], which is a more superficial spreading bacterial infection. Unlike the well-demarcated plaques of erysipelas, cellulitis typically presents as an ill-demarcated and diffuse swelling.

> [!warning] Diagram Alert
> cross section of skin showing the depth of infection in cellulitis involving the lower dermis and subcutaneous tissue compared to the more superficial erysipelas

### Etiology 
The infection typically occurs when bacteria breach the epidermal barrier through a superficial break in the skin, such as a thorn prick, surgical wound, or web intertrigo.

| Causative Organism | Clinical Context |
| :--- | :--- |
| **Group A Streptococci** (*[[Streptococcus pyogenes]]*) | The most common cause of typical cellulitis. |
| **[[Staphylococcus aureus]]** | Less frequent cause of typical cellulitis, but highly relevant in the era of methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections\|MRSA]]). |
| **[[Streptococcus agalactiae]]** (*Group B Streptococci*) | Can cause cellulitis in adults predisposed by [[diabetes mellitus]], neurologic impairment, cirrhosis, or peripheral vascular disease, as well as in infants. |
| **Pasteurella multocida** | Associated with animal bites (especially cats and dogs) and can cause cellulitis in patients with chronic [[lymphedema]]. |
| **Vibrio vulnificus** | Causes rapidly progressive, necrotizing cellulitis and [[Sepsis\|septicemia]] following exposure to saltwater or preparation of raw seafood. |
| **Chromobacterium violaceum** | A soil and water saprophyte that can cause local cellulitis progressing to fatal septicemia, especially in patients with [[Chronic Granulomatous Disease]]. |

### Predisposing Factors
Several local and systemic factors compromise the skin barrier or local immunity, increasing the risk of recurrent cellulitis.

**Mnemonic to remember predisposing factors: VALID TOP**
*   **V** - Venous stasis
*   **A** - Alcoholism
*   **L** - Lymphedema (with or without lymphangiectasias)
*   **I** - [[Acquired Immunodeficiency Syndrome|Immunodeficiency]] / Irradiation (prior)
*   **D** - Diabetes mellitus
*   **T** - [[Tinea pedis]] (portal of entry)
*   **O** - [[Obesity]]
*   **P** - Prosthetic surgery of the knee / Phlebectomy (saphenous)

### Clinical Features
*   **Morphology**: Presents as an ill-demarcated, diffuse, erythematous, indurated plaque.
*   **Signs of Inflammation**: Affected areas exhibit redness, heat, swelling, and severe pain. Expanding erythema around a pre-existing leg ulcer with increasing pain is a hallmark sign of invasive infection.
*   **Sites of Predilection**: Most frequently affects the lower extremities (legs). 
*   **Systemic Symptoms**: [[Fever]], chills, and malaise frequently accompany the cutaneous findings.
*   **Complications**: May progress to localized abscess formation, [[tissue necrosis]], or septicemia. Chronic recurrent bouts of cellulitis and bacterial lymphangitis can permanently obstruct major lymphatic channels, eventually culminating in elephantiasis nostras.

### Diagnosis
The diagnosis of cellulitis is primarily clinical. 
*   **Cultures**: Surface cultures and Gram stains of ulcers often only demonstrate colonizing bacteria and are not definitive. If confirmation is required, a deep skin biopsy for [[Aneurysmal Bone Cyst#Histology|histology]] and tissue homogenate culture is the most effective method to isolate the true invasive pathogen. Blood cultures can be drawn if septicemia is suspected.
*   **Differential Diagnosis**: It is critical to differentiate true cellulitis from non-infectious mimics, including subcutaneous sarcoidosis (which can masquerade as cellulitis), [[fixed drug eruption]] (large erythematous plaques), and [[erythema induratum]]. 

### Treatment and Management

#### General Measures
*   **Bed Rest and Elevation**: Elevating the affected limb above the level of the heart decreases [[edema]] and promotes healing.
*   **Compression Therapy**: In cases associated with chronic lymphedema or venous insufficiency, graded compression stockings and elastic support are essential to prevent recurrence, once the acute infection is managed.
*   **Wound Care**: Gentle debridement of any necrotic tissue and application of appropriate dressings. Metronidazole gel can be applied to foul-smelling ulcers to eliminate anaerobic bacteria overgrowth.

#### Pharmacological Therapy
*   **Empiric Therapy (Uncomplicated)**: For standard outpatient management, empiric therapy with [[dicloxacillin]] or cephalexin for 5 days is typically sufficient to cover Group A Streptococci and methicillin-sensitive Staphylococcus aureus ([[Staphylococcal infections|MSSA]]).
*   **Suspected MRSA Infection**: If the patient has risk factors for MRSA, effective oral options include [[clindamycin]], trimethoprim-sulfamethoxazole ([[Cotrimoxazole|TMP-SMX]]), [[doxycycline]], or oral [[linezolid]]. 
    *   *Note*: Because TMP-SMX and doxycycline do not provide adequate coverage for Group A Streptococci, they must be combined with cephalexin or penicillin if a mixed infection is suspected; alternatively, clindamycin monotherapy covers both pathogens.
*   **Severe or Hospitalized Cases**: Intravenous [[vancomycin]], linezolid, or 1 to 2 million units of intravenous crystalline penicillin G every 4 hours for 2-3 days, followed by intramuscular procaine penicillin.
*   **Special Circumstances**:
    *   *Animal Bites (e.g., Pasteurella multocida)*: Amoxicillin-clavulanate is the treatment of choice.
    *   *Saltwater Exposure (e.g., Vibrio vulnificus)*: Aggressive intravenous antibiotics such as doxycycline combined with ceftriaxone, along with urgent surgical debridement.
*   **Prophylaxis for Recurrent Disease**: For patients suffering from chronic recurrent cellulitis, long-term maintenance antibiotic therapy with lower doses (e.g., 250 mg of cephalexin or penicillin daily), or periodic intramuscular injections of benzathine penicillin, can drastically reduce recurrence rates.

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
