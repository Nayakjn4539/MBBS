---
status: pending
tags: []
subject: Dermatology
topic: Mycobacterial Infections
up: 74
---
# Erythema Nodosum Leprosum and Reversal Reactions

### Reactions in Leprosy ([[National Leprosy Eradication Programme|Lepra Reactions]])

The chronic, indolent course of [[Leprosy|Hansen's disease]] (leprosy) can be interrupted by acute, immunologically mediated episodes known as lepra reactions. These reactions are classified into **Type 1 Lepra Reaction** (also known as Reversal Reaction) and **Type 2 Lepra Reaction** (also known as Erythema Nodosum Leprosum or ENL).

#### Precipitating Factors
Reactions can be triggered by various stimuli that alter the patient's immune status:
*   Initiation of [[multidrug therapy]] (MDT).
*   Intercurrent infections.
*   Immunization.
*   Pregnancy and [[parturition]].
*   Physical or psychological stress.

> [!warning] Diagram Alert
> Flowchart illustrating the trigger factors and immune pathways leading to Type 1 and Type 2 lepra reactions

---

### Type 1 Lepra Reaction (Reversal Reaction)

*   **Pathogenesis:** Represents a **Type IV (delayed) hypersensitivity reaction**. It occurs due to an abrupt alteration in [[Cell Mediated Immunity]] (CMI) against [[Mycobacterium leprae]].
    *   *Upgrading Reaction:* Immunity improves, shifting the disease towards the tuberculoid pole.
    *   *Downgrading Reaction:* Immunity worsens, shifting the disease towards the lepromatous pole (classically seen during pregnancy).
*   **Susceptible Disease Spectrum:** Occurs in immunologically unstable borderline categories: Borderline Tuberculoid (BT), Borderline Borderline (BB), and Borderline Lepromatous (BL) leprosy.

#### Clinical Features
*   **Cutaneous Findings:** **Pre-existing skin lesions** become suddenly acutely inflamed, appearing red, swollen, edematous, and tender. Upgrading reactions typically involve fewer lesions, while downgrading reactions may show diffuse involvement with new lesions appearing.
*   **Neurological Findings:** **Severe neuritis** is the hallmark. Affected nerves become acutely enlarged and tender. This can lead to sudden loss of nerve function, presenting as motor loss or paralysis (a medical emergency!).
*   **Systemic Findings:** Constitutional symptoms like fever are notably **absent**.
*   **Histopathology:** Characterized by perivascular and perineural [[edema]] with a dense infiltrate of [[lymphocytes]].

---

### Type 2 Lepra Reaction (Erythema Nodosum Leprosum - ENL)

*   **Pathogenesis:** Represents a **Type III (immune complex-mediated) hypersensitivity reaction**. Enhanced antibody production reacts with a high mycobacterial antigen load, forming immune complexes that deposit in the vascular endothelium and surrounding tissues.
*   **Susceptible Disease Spectrum:** Occurs in patients with a high bacterial load, specifically Borderline Lepromatous (BL) and Lepromatous Leprosy (LL).

#### Clinical Features
*   **Cutaneous Findings:** Eruption of **crops of new, erythematous, tender, evanescent subcutaneous nodules**. They are most commonly distributed over the extensor surfaces of the limbs and the forehead. In severe cases, these nodules may undergo ulceration.
*   **Neurological Findings:** Neuritis may or may not be present, but is generally milder than in Type 1 reactions.
*   **Systemic Findings:** **Severe constitutional symptoms** are a defining feature, including high [[fever]], malaise, anorexia, and arthralgias.
*   **Visceral Involvement:** Multi-organ involvement is common due to widespread immune complex deposition:
    *   **Eyes:** Iridocyclitis
    *   **Liver & Spleen:** Hepatitis, [[Chronic Liver Disease|hepatosplenomegaly]]
    *   **Testes:** [[Orchitis]] (in males)
    *   **Kidneys:** [[Glomerulonephritis]]
    *   **Musculoskeletal:** [[Arthritis]]
    *   **Heart:** [[Myocarditis]]

> **Mnemonic for Type 2 ENL Visceral Features:** **"OH FIRE"**
> **O**rchitis
> **H**epatomegaly
> **F**ever (severe)
> **I**ridocyclitis
> **R**enal involvement (Glomerulonephritis)
> **E**rythematous tender nodules

---

### Comparison of Lepra Reactions

| Feature | Type 1 Reaction (Reversal Reaction) | Type 2 Reaction (Erythema Nodosum Leprosum) |
| :--- | :--- | :--- |
| **Hypersensitivity Type** | Type IV (Cell-mediated) | Type III (Immune complex-mediated) |
| **Leprosy Spectrum** | BT, BB, BL | BL, LL |
| **Skin Lesions** | Inflammation of **pre-existing lesions** | Appearance of **new, tender, erythematous nodules** |
| **Neuritis** | Severe; high risk of permanent nerve damage | Variable; usually milder |
| **Systemic Symptoms** | Absent (No fever) | Severe (High fever, malaise) |
| **Visceral Involvement** | None | Present (Liver, spleen, eyes, testes, kidneys) |

> **Mnemonic for Hypersensitivity Types:** **"1-4, 2-3"**
> Type **1** reaction = Type **4** hypersensitivity.
> Type **2** reaction = Type **3** hypersensitivity.

---

### Management of Lepra Reactions

The primary goal of managing lepra reactions is to halt inflammation, prevent permanent nerve damage, and clear the infection.

**1. General Principles:**
*   **DO NOT stop multidrug therapy (MDT):** Antileprotic medications must be continued uninterrupted during any reaction.
*   **Mild Reactions:** May be managed with supportive care, bed rest, and NSAIDs (NSAIDs) or [[aspirin]].

**2. Management of Severe Type 1 Reactions:**
*   **Drug of Choice:** Systemic corticosteroids (e.g., Prednisolone). These are critical to rapidly reduce inflammation and prevent irreversible nerve damage, and are safe to use during pregnancy.
*   *Surgical Intervention:* In cases of an impending nerve abscess, surgical incision and drainage combined with systemic steroids are indicated.

**3. Management of Severe Type 2 Reactions (ENL):**
*   **Drug of Choice:** Systemic corticosteroids.
*   **Alternative/Adjunct Agents:**
    *   **[[Thalidomide]]:** Highly effective for ENL as it inhibits tumor necrosis factor-alpha (TNF-α). **Crucial Note:** It is absolutely contraindicated in women of childbearing age due to severe teratogenicity.
    *   **[[Clofazimine]]:** Administered at higher doses to leverage its anti-inflammatory properties.
    *   **[[Chloroquine]]:** Used as a second-line anti-inflammatory agent.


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
