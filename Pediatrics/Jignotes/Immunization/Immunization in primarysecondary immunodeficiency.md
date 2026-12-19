---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 185
---

# Immunization in primarysecondary immunodeficiency

### General Principles of Immunization in Immunodeficiency

The approach to immunizing a child with an immunocompromised status requires careful consideration of the type of vaccine and the specific nature of the immune defect. The core principles are based on maximizing protection while avoiding the risk of vaccine-induced disseminated infections.

*   **[[Live attenuated vaccines]]**: Generally **contraindicated** in children with impaired immune responses, whether caused by a primary immunodeficiency, disease state, or treatment with [[Topical and Systemic Corticosteroids|corticosteroids]] or other immunosuppressive drugs. Administering these can lead to severe, uncontrolled replication of the vaccine strain, resembling a natural or fatal infection.
*   **Killed vaccines** and **toxoids**: Safe to administer, though the host's immune response and resulting immunogenicity may be reduced compared to a healthy child.
*   **[[Passive immunization]]**: Frequently utilized for protection, either as regular [[Immunoglobulins|intravenous immunoglobulin]] (IVIg) or subcutaneous immunoglobulin (SCIg) replacement therapy for primary defects, or as specific post-exposure prophylaxis (e.g., varicella-zoster immunoglobulin).

> [!warning] Diagram Alert
> Algorithm for deciding vaccine safety based on host immune status and vaccine type (live vs. killed)

### Vaccine-Specific Guidelines

#### Poliovirus Vaccines
*   **[[Poliomyelitis|Oral Polio Vaccine]] (OPV)**: It is a live attenuated vaccine and is strictly **contraindicated** in both the immunocompromised host and their household contacts. There is a high risk of vaccine-associated paralytic polio (VAPP) in these individuals.
*   **[[Poliomyelitis vaccine\|Inactivated Polio Vaccine]] (IPV)**: This is a killed vaccine and is safe and allowed in immunodeficient and preterm infants.

#### Measles, Mumps, and Rubella (MMR / MR)
*   **Contraindications**: Contraindicated in severely immunocompromised children, pregnant women, and symptomatic [[HIV  AIDS\|HIV infection]] with a Antiretroviral Drugs < 15%.
*   **Steroid Therapy Rule**: Avoid administration for **1 month** if the child has been on high-dose corticosteroids (e.g., >14 days of [[prednisolone]] 2 mg/kg or equivalent).

#### Pneumococcal and Influenza Vaccines
*   **Highly Recommended**: Immunocompromised patients are at a high risk for invasive pneumococcal disease and severe respiratory infections. 
*   **Indications**: The [[pneumococcal vaccine]] and annual [[influenza vaccine]] are strongly recommended for high-risk groups including those with HIV infection, asplenia, chronic renal disease, and those on immunosuppressive therapy.

---

### Immunization in Specific Immunodeficiency States

#### 1. Human Immunodeficiency Virus (HIV) Infection
Children with HIV infection are highly susceptible to recurrent bacterial infections and [[AIDS#Opportunistic Infections|opportunistic infections]].
*   **Inactivated Vaccines**: HIV-infected children should receive the normal schedule of killed vaccines/toxoids.
*   **Live Vaccines**: 
    *   *Asymptomatic Infants*: May safely receive live attenuated vaccines.
    *   *Symptomatic/Severe Immunosuppression*: Live vaccines (like MMR) are contraindicated, especially if CD4 < 15%.
*   **Special Additions**: Pneumococcal vaccine and influenza vaccine are highly recommended.

#### 2. Asplenia and Splenic Dysfunction
Patients without a functioning spleen (e.g., post-splenectomy, sickle-cell anaemia) have a profound defect in clearing polysaccharide encapsulated organisms.
*   **Targeted Immunization**: Crucial vaccines include Haemophilus influenzae type B (Hib), [[Meningococcal vaccine]], and Pneumococcal vaccine. Influenza vaccine is also recommended.
*   **Timing for Surgery**: If elective splenectomy is planned, vaccines (like the polyvalent polysaccharide pneumococcal vaccine and Hib) should ideally be administered at least **2 weeks prior to surgery**.

#### 3. Drug-Induced Immunosuppression (Secondary Immunodeficiency)
Use of medications like [[methotrexate]], [[cyclophosphamide]], or prolonged corticosteroids impairs cellular and humoral immunity.
*   **During Therapy**: Administration of live vaccines is strictly contraindicated. 
*   **Washout Periods for Live Vaccines**:
    *   Wait **at least 3 months** after stopping corticosteroids or other immunosuppressive drugs.
    *   Wait **at least 6 months** after stopping [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] or generalised [[Breast - Radiotherapy|radiotherapy]].
    *   For [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]: Children should be immunized with pneumococcal and varicella vaccines only once remission is achieved and they are off steroids for at least **4 weeks**.

#### 4. Primary Immunodeficiencies
Disorders like Severe Combined Immune Deficiency (SCID), X-linked agammaglobulinaemia (XLA), and [[Common Variable Immunodeficiency]] (CVID) severely impair the immune response.
*   **Vaccination**: Live vaccines are completely avoided. Killed vaccines may be administered, but the host may fail to mount an adequate antibody response (e.g., evaluating B cell function via pre- and post-vaccination antibody titers to tetanus or pneumococcus).
*   **Replacement Therapy**: Mainstay of immune protection is regular infusions of intravenous immunoglobulin (IVIg) or subcutaneous immunoglobulin (SCIg) alongside prophylactic antibiotics.

---

### Post-Exposure Prophylaxis (Passive Immunization)

When an immunocompromised child is exposed to a severe vaccine-preventable viral illness, passive immunization is life-saving since their immune system cannot fight the infection and they cannot receive live emergency vaccines.

| Exposure / Infection | Prophylactic Agent & Protocol |
| :--- | :--- |
| **[[Measles]]** | Normal immunoglobulin (0.5 mL/kg IM) given within 6 days of exposure, irrespective of previous immune status. |
| **[[Chickenpox]] / [[HSV Infection\|Herpes Zoster]]** | Varicella-zoster immunoglobulin (VZIG) given within 48–72 hours of exposure. Systemic aciclovir should also be considered to attenuate disease severity. |
| **[[Hepatitis A]]** | Intramuscular normal immunoglobulin is indicated for the immunocompromised if their antibody response to the active vaccine is unlikely to be adequate. |

> **Mnemonic:** 
> *For Immunodeficiency Vaccines:* **"Killed is Chill, Live is Lethal"**
> (Killed vaccines are generally safe to give, whereas live attenuated vaccines can cause fatal disseminated disease and must be avoided).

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
