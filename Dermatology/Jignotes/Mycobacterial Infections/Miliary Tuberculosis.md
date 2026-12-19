---
status: pending
tags: []
subject: Dermatology
topic: Mycobacterial Infections
up: 70
---

# Miliary Tuberculosis

Miliary tuberculosis is a severe, disseminated form of [[cutaneous tuberculosis]] that arises from an endogenous source via hematogenous spread. It represents the pole of the disease spectrum characterized by the least effective host immunity. 

#### Pathogenesis and Host Immunity
*   **Source of Infection:** Endogenous, resulting from the hematogenous dissemination of [[Mycobacterium tuberculosis]] from a primary internal focus.
*   **Immune Status:** Occurs in patients with extremely poor [[Cell Mediated Immunity]]. 
*   **Associated Conditions:** Often seen in severely immunocompromised individuals, such as those undergoing long-term corticosteroid therapy or renal transplant recipients.

#### Histopathology
Because of the profound lack of host resistance, the classic well-formed caseating granulomas seen in highly immune variants of [[tuberculosis]] are not formed. Instead, the microscopic pathology is distinct:
*   **Tissue Architecture:** Reveals focal areas of [[Tissue Necrosis|necrosis]] and abscess formation.
*   **Cellular Infiltrate:** The necrotic areas are surrounded by a prominent zone of [[macrophages]].
*   **Bacterial Load:** Lesions contain **numerous** tubercle bacilli, reflecting unchecked bacterial proliferation.

> [!warning] Diagram Alert
> Histopathology of acute miliary tuberculosis showing focal areas of necrosis and abscess formation, surrounded by a zone of macrophages filled with numerous acid-fast tubercle bacilli

#### Diagnosis and Immunological Testing
Diagnostic tests that rely on host immune memory are notoriously unreliable in miliary tuberculosis due to profound immune anergy:
*   **Purified protein derivative (PPD) Test:** Frequently yields a negative result. In fact, a negative tuberculin reaction is considered very strong evidence *against* almost all forms of cutaneous tuberculosis **except** for miliary tuberculosis.
*   **Interferon-gamma release assay (IGRA):** May also be negative due to the lack of an effective cellular immune response.

#### Summary of Disease Profile

| Feature | Characteristic Finding in Miliary TB |
| :--- | :--- |
| **Route of Transmission** | Endogenous (hematogenous spread) |
| **Host Immunity** | Least effective / Profoundly low |
| **Histological Hallmark** | Necrosis and abscess formation surrounded by macrophages |
| **Bacillary Load** | Multibacillary (Numerous tubercle bacilli) |
| **PPD / IGRA Status** | Often Negative (Anergy) |

#### Mnemonic for Miliary Tuberculosis Features
Remember the acronym **M-A-N-I-A**:
*   **M**acrophages surround the lesions.
*   **A**bscess formation and necrosis are prominent.
*   **N**umerous tubercle bacilli are present.
*   **I**mmunity is the *least effective*.
*   **A**nergy leads to negative PPD and IGRA tests.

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
