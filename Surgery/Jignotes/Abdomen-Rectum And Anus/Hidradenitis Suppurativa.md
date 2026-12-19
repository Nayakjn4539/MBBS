---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Rectum And Anus
up: 399
---


# Hidradenitis Suppurativa (Verneuil’s Disease)

Hidradenitis Suppurativa (HS) is a chronic, recurrent, suppurative, and scarring inflammatory disease affecting the skin bearing [[Sweat#Apocrine Sweat Glands|apocrine sweat glands]]. In the context of the abdomen, rectum, and anus, it predominantly affects the **perianal**, **perineal**, and **inguinal** regions.

### Etiology and Pathogenesis
The exact cause is unknown, but it involves the occlusion of the follicular infundibulum (hair follicle), leading to follicular rupture and a subsequent vigorous inflammatory response.

*   **Primary Site:** Apocrine sweat glands.
*   **Predisposing Factors:**
    *   **Smoking:** A major risk factor.
    *   **Obesity:** Mechanical friction and hormonal factors.
    *   **Genetic predisposition:** Familial clustering is observed.
    *   **Hormonal influence:** Post-pubertal onset; androgen influence.
    *   **Associated conditions:** [[Diabetes mellitus]], [[Crohn's disease]], metabolic syndrome.

### Clinical Features
The condition is characterized by a triad of:
1.  **Deep-seated nodules/abscesses.**
2.  **Draining sinuses.**
3.  **Fibrosis/Scarring.**

**Specific features in the Perianal/Inguinal Region:**
*   **Presentation:** Patients present with recurrent painful boils, discharge of pus (often foul-smelling), and itching in the anal region.
*   **Lesions:**
    *   Multiple subcutaneous nodules that may coalesce.
    *   **Comedones:** Double-ended blackheads are a hallmark feature.
    *   **Sinus tracts:** Complex, interconnecting subcutaneous tracts that discharge purulent or serosanguinous fluid.
    *   **Scarring:** Extensive fibrosis leads to "bridge scars" and deformity of the perianal region.
*   **Chronicity:** The disease is chronic and relapsing.

> [!warning] Diagram Alert
> Drawing of the perianal region showing multiple sinus openings, scarring, and induration characteristic of Hidradenitis Suppurativa vs. a simple Fistula-in-Ano

### Staging
The **Hurley Staging System** is clinically used to grade the severity of the disease.

| Stage | Description |
| :--- | :--- |
| **Stage I** | Abscess formation (single or multiple) without sinus tracts or scarring. |
| **Stage II** | Recurrent abscesses with sinus tracts and scarring. Single or multiple widely separated lesions. |
| **Stage III** | Diffuse or near-diffuse involvement, or multiple interconnected tracts and abscesses across the entire area. |

### Differential Diagnosis
In the perianal region, HS must be distinguished from other causes of multiple sinuses and suppuration:

1.  **[[Fistula-in-ano]]:**
    *   HS usually has **no internal opening** into the anal canal (non-cryptoglandular), whereas fistula-in-ano originates from the dentate line.
    *   HS involves the skin and subcutaneous tissue; anal fistulas traverse the sphincters.
2.  **Crohn's disease:** Can present with multiple perianal fistulas. Look for other GI symptoms.
3.  **Pilonidal sinus:** Usually located in the natal cleft, contains hair.
4.  **[[Tuberculosis]]:** Can cause multiple discharging sinuses with undermined edges.
5.  **[[Lymphogranuloma venereum]] (LGV):** Sexually transmitted; associated with massive lymphadenopathy.
6.  **Cutaneous Malignancy:** [[Squamous cell carcinoma]] or [[Basal cell carcinoma]].

### Investigations
*   **Discharge Study:** Culture and sensitivity to rule out specific bacterial infections (e.g., MRSA).
*   **Biopsy:** Essential in chronic cases to rule out:
    *   Tuberculosis.
    *   Squamous cell carcinoma (Marjolin's ulcer).
*   **Imaging:**
    *   **MRI Pelvis:** To delineate the extent of sinus tracts and exclude high anal fistulas or deep extensions.
    *   **Colonoscopy:** To rule out [[inflammatory bowel disease]] if Crohn's is suspected.

### Management
Management is difficult and requires a multidisciplinary approach.

#### 1. General Measures
*   **Lifestyle modification:** Smoking cessation is crucial.
*   **Weight loss:** To reduce friction and maceration.
*   **Hygiene:** Use of antiseptic soaps; wearing loose-fitting, non-compressive clothing.

#### 2. Medical Management
Used for Stage I and II, or to downstage disease prior to surgery.
*   **Topical Therapy:** [[Clindamycin]] 1% lotion or resorcinol cream.
*   **Systemic Antibiotics:**
    *   Acute episodes: Penicillins, cephalosporins.
    *   Maintenance/Chronic: Long-term courses (10–12 weeks) of **Clindamycin** and **[[Rifampicin]]** combination, or **[[Antibacterials that Cause misreading of m-RNA|Tetracycline]]** / **[[Doxycycline]]**.
*   **Retinoids:** Isotretinoin (0.25–0.4 mg/kg) may be useful in early stages.
*   **Biologics:** Anti-TNF agents like **[[Infliximab]]** or **[[Adalimumab]]** are used for moderate to severe disease resistant to standard therapy.
*   **Hormonal therapy:** Anti-androgens (e.g., Cyproterone acetate) in females.

#### 3. Surgical Management
Surgery is the definitive treatment for persistent or Stage III disease.
*   **Incision and Drainage (I&D):** For acute abscesses. Note: High recurrence rate if used as sole treatment.
*   **Deroofing/Laying Open:** For localised sinus tracts. The roof of the tract is excised, and the floor is curetted.
*   **Wide Local Excision:** The treatment of choice for severe perianal HS.
    *   Involves radical excision of all affected skin and subcutaneous tissue down to the deep fascia.
    *   The defect can be left to heal by **secondary intention** (often preferred in the dirty perianal area), or closed via **skin grafting** or **flap reconstruction**.
    *   Colostomy may be required temporarily in severe perianal cases to allow wound healing without fecal contamination.

### Complications
*   **Squamous cell carcinoma (Marjolin's ulcer):** Can develop in long-standing chronic sinuses. Any rapidly changing or non-healing area should be biopsied.
*   **Sepsis:** Systemic spread of infection.
*   **Fistula formation:** Extension into the rectum or urethra.
*   **Anal stricture:** Due to chronic scarring.
*   **Lymphatic obstruction:** Leading to lymphedema of the genitalia.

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
