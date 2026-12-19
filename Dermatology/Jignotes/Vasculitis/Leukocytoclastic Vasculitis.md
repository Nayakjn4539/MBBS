---
status: pending
tags: []
subject: Dermatology
topic: Vasculitis
up: 169
---

# Leukocytoclastic Vasculitis (LCV)

### Overview

`Leukocytoclastic Vasculitis (LCV), also known as `cutaneous small-vessel vasculitis, is an inflammatory disorder affecting the small blood vessels of the skin. It is characterized histologically by a perivascular neutrophilic infiltrate and the presence of `nuclear debris (leukocytoclasia) derived from fragmented neutrophils. LCV can present as an isolated cutaneous condition or serve as the initial manifestation of mixed small-vessel and medium-vessel systemic vasculitis, such as [[Microscopic polyangiitis]] (MPA).

### Etiology

In most series, approximately 50% of `cutaneous LCV cases are idiopathic. The remaining 50% are triggered by a variety of identifiable internal or external factors.

\*Mnemonic to remember the causes of LCV: **CINDI\***

- **C** - [[Dermatological Signs#Connective Tissue Diseases|Connective tissue diseases]]
- **I** - `Infections
- **N** - `Neoplasms
- **D** - `Drugs
- **I** - `Idiopathic

| Category                       | Specific Triggers and Associations                                                                                                                                                                                                                          |
| :----------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Idiopathic**                 | Represents the majority (approx. 50%) of cases.                                                                                                                                                                                                             |
| **Drugs**                      | Virtually every class of medication has been reported as a cause. The onset can range from hours to years after the start of the medication.                                                                                                                |
| **Infections**                 | β-hemolytic Streptococcus group A, [[Mycoplasma Pneumoniae\|Mycoplasma]], [[Mycobacterium tuberculosis]] (rarely), `Hepatitis B virus, [[Hepatitis C\|Hepatitis C virus]], and [[Brucellosis]].                                                         |
| **Connective Tissue Diseases** | LCV can occur in association with, or as the presenting sign of, underlying [[autoimmune diseases]] and `connective tissue diseases`.                                                                                                                       |
| **Neoplasms**                  | Associated with lymphoproliferative neoplasms (e.g., [[Leukemia]]) and solid tumors (e.g., `lung cancer, `colon cancer, genitourinary cancer, and [[breast cancer]]). A recurrence of LCV may herald the return of a previously treated malignancy. |

_(Note: Secondary LCV-like changes can also be observed adjacent to suppurative folliculitis and at the base of chronic ulcers)_

### Clinical Evaluation and Laboratory Workup

Differentiating benign `cutaneous vasculitis (often drug-induced or postinfectious) from cases with serious systemic involvement is critical.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise clinical evaluation of a patient presenting with suspected leukocytoclastic vasculitis, starting from history taking to baseline screening and advanced systemic laboratory tests.

**1. History and Physical Examination**

- Focus on recent drug intake (including over-the-counter medications).
- Screen for recent [[Hypopharyngeal Disorders#Infectious Disorders|infectious disorders]] or prior associated diseases.
- Perform a thorough review of systems and physical examination to rule out systemic involvement.

**2. Baseline Screening (For patients with a clear drug history who are clinically well)**

- `Urinalysis: Essential to check for [[proteinuria]] and casts, which indicate `renal involvement.

**3. Standard Laboratory Screen (For patients with no obvious cause)**

- `Complete blood count (CBC)
- `Basic metabolic panel (BMP)
- `Urinalysis`
- Strep throat culture or [[Rheumatic Fever|Antistreptolysin O titer]] (ASO)
- Hepatitis B serology and `Hepatitis C serology
- `Antinuclear antibodies (ANA)
- [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis|Rheumatoid factor]] (RF)
- `ESR (ESR) and `Chest X-ray (to rule out systemic involvement)

**4. Advanced Diagnostics (If systemic or atypical disease is suspected)**

- `Serum protein electrophoresis
- `Serum complements
- `Antineutrophil cytoplasmic antibodies (ANCAs)
- `Cryoglobulins

### Histopathology and Immunopathology

A skin biopsy is mandatory to confirm the diagnosis of LCV.

- **Routine Histopathology (H&E):** Demonstrates a `perivascular neutrophilic infiltrate` around small vessels accompanied by `nuclear debris` (leukocytoclasia). In entities like `Microscopic polyangiitis`, necrotizing LCV can be found extending into the `reticular dermis.
- **Direct Immunofluorescence (DIF):** Reveals perivascular deposition of immune complexes. The presence of `IgM deposition is common. DIF is critically important to identify the presence of IgA deposition, which establishes the diagnosis of [[Henoch-Schönlein Purpura|IgA vasculitis]] (Henoch-Schönlein purpura).

### Management and Treatment

Treatment relies heavily on disease severity, chronicity, and the presence of systemic symptoms. In many acute cases, `cutaneous LCV` is self-limiting once the trigger is removed.

| Treatment Tier                         | Management Strategy / Pharmacotherapy                                                                                                                                                                                                                                                                                            |
| :------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **General Measures**                   | Eliminate identifiable triggers (e.g., withdraw offending drugs, treat underlying infections). Advise `bed rest.                                                                                                                                                                                                                 |
| **Acute / Mild Disease**               | Usually requires no long-term therapy as a brief course leads to resolution. A short course of `systemic corticosteroids may be used. _(Long-term systemic corticosteroids are contraindicated for chronic LCV)._                                                                                                                |
| **First-Line Chronic / Refractory**    | `Colchicine or [[Dapsone]].                                                                                                                                                                                                                                                                                                      |
| **Immunosuppressive Agents**           | Used when colchicine or dapsone are ineffective:<br>• [[Mycophenolate mofetil]] (MMF): 2–3 g/day<br>• [[Methotrexate]]: 5–25 mg/week<br>• [[Azathioprine]]: 50–200 mg/day (2–3.5 mg/kg/day). \*Dosing must be guided by `thiopurine methyltransferase (TPMT) levels.\*                                                           |
| **Severe / Highly Refractory Disease** | • [[Cyclophosphamide]] (or monthly IV pulses of steroids/cyclophosphamide)<br>• [[Cyclosporine]]: 3–5 mg/kg/day<br>• Tumor necrosis factor blockers: [[Infliximab]] and [[Etanercept]] (_Caution: Paradoxically, TNF blockers can also cause vasculitis_)<br>• [[Rituximab]]: Proven effective in strictly refractory cases. |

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
