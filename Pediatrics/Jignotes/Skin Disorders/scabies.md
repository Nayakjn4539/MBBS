---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 542
---

### Scabies

**Etiopathogenesis**
Scabies is a highly contagious skin infestation caused by the 8-legged ectoparasite mite, *Sarcoptes scabiei* (var. *hominis*), which measures less than 0.5 mm in diameter. 
*   **Transmission:** Occurs primarily through direct, close personal contact with an infested individual or via fomites (such as clothing and bedding). 
*   **Pathology:** The female mite burrows through the stratum corneum of the [[epidermis]] to lay eggs, releasing saliva and feces that trigger an intense delayed hypersensitivity reaction and [[inflammation]].

**Clinical Features**
The hallmark of scabies is **intense pruritus** (itching) that is characteristically **worse at night**. 
*   **Primary Lesions:**
    *   **Burrows:** Pathognomonic for scabies. These appear as 1–10 mm dark, thread-like, serpentine or curvilinear greyish lines with a minute papule or vesicle at the advancing end (readily visible in only 10–20% of cases).
    *   Intensely itchy erythematous papules and vesicles occurring in recurrent crops.
*   **Secondary Lesions:** Arise due to intense scratching. These include excoriations, weeping lesions, crusting, and eczematization. Firm, intensely pruritic **nodular lesions** may develop, particularly on the genitalia (scabetic nodules).

**Age-Specific Distribution**
*   **Infants and Young Children:** Present with a generalized vesiculopapular rash. The face, scalp, neck, palms, and soles are frequently involved. Because infants cannot scratch effectively, they often present with severe irritability, poor sleeping, and poor feeding. 
*   **Older Children and Adults:** The face and scalp are typically spared. Lesions preferentially affect the finger webs and toe webs, flexures (wrists, axillae, elbows), umbilical area, buttocks, and genitals.

> [!warning] Diagram Alert
> Body map illustrating the characteristic distribution of scabetic lesions comparing infants (face, palms, soles) versus older children/adults (web spaces, flexures, genitalia)

**Complications**
*   **Secondary bacterial infection:** Frequently caused by scratching, leading to superinfection with *[[Staphylococcus aureus]]* or *[[Streptococcus pyogenes]]* (presenting as [[impetigo]], [[cellulitis]], or [[erysipelas]]).
*   **[[Glomerulonephritis#Acute Glomerulonephritis|Acute glomerulonephritis]]:** Can occur secondary to nephritogenic strains of streptococcal superinfection.
*   **[[HSV Infection|Eczema herpeticum]] or Eczema exacerbation:** Scabies can mimic or trigger severe flares in patients with underlying atopic eczema.

**Diagnosis**
*   Diagnosis is primarily clinical, based on the classic triad:
    1.  Nocturnal pruritus
    2.  Characteristic distribution of lesions (especially burrows)
    3.  Positive history of similar symptoms in household contacts or family members.
*   **Definitive Diagnosis:** [[Carcinoma of Oral Cavity and Tongue#Microscopy|Microscopy]] of skin scrapings taken from a burrow, which reveals the mite, its eggs, or fecal pellets (scybala).

**Management**
Treatment requires a comprehensive approach targeting the patient, close contacts, and the environment.

**General Measures**
*   **Simultaneous Treatment:** The index case and **all household members** and close contacts must be treated simultaneously, regardless of whether they are symptomatic.
*   **Environmental Control:** All clothing, bed linen, and towels used in the past few days must be machine washed in hot water. 
*   **Symptomatic Relief:** Prescribe oral antihistamines (e.g., hydroxyzine or [[diphenhydramine]]) to reduce pruritus, especially at night. Itching may persist for 1–2 weeks post-treatment due to lingering hypersensitivity. 
*   **Treating Complications:** Secondary bacterial infections require short courses of oral or topical antibiotics (e.g., flucloxacillin or co-amoxiclav). 

**Pharmacotherapy (Scabicides)**
Topical agents must be applied to the **entire body** (from the neck down in older children/adults; including the face, scalp, neck, and ears in infants) after a bath, paying special attention to interdigital web spaces, genitals, and under the nails.

*   **Topical [[Permethrin]] (5% Cream):** **Drug of choice**. Applied thoroughly and left on for 8–14 hours (usually overnight) before washing off. Highly effective and safe.
*   **Topical Gamma benzene hexachloride (Lindane 1%):** Applied as a single overnight application to dry hair/skin. A second application is used after 7 days. *Caution: Associated with neurotoxicity; largely replaced by permethrin.*
*   **Topical [[Medical Entomology Insecticides and Control Measures|Malathion]] (0.5% lotion):** Applied to the entire body and left on for a stipulated time.
*   **Oral [[Ivermectin]]:** Used for recalcitrant, extensive, or crusted scabies. Administered as a single oral dose of 200 µg/kg, typically repeated after 14 days. 
    *   *Contraindication:* Avoid in children under 5 years of age.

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
