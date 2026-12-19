---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 929
---

# Lichen Planus

**Lichen planus** is a chronic dermatosis characterized by distinct inflammatory skin and mucosal lesions. It is an immunologically mediated condition that manifests with an insidious onset and is typically intensely pruritic.

#### Clinical Features
The clinical presentation is best remembered using a classic medical mnemonic.

> **Mnemonic: The 6 P's of Lichen Planus**
> *   **P**lanar (flat-topped)
> *   **P**olygonal
> *   **P**ruritic
> *   **P**urple (violaceous)
> *   **P**apules
> *   **P**laques

**Key Clinical Characteristics:**
*   **Surface Appearance:** The shining papules often feature a network of fine, reticular white lines on their surface known as **Wickham striae**.
*   **Distribution:** Lesions typically present symmetrically.
*   **Sites of Predilection:** 
    *   Flexor surfaces of the wrists and forearms
    *   Elbows and legs
    *   [[External genitalia]]
    *   Oral mucosa (especially the buccal mucosa), where involvement classically presents as prominent Wickham striae.

#### Aetiology and Associations
While the exact pathogenesis of Lichen planus remains largely unknown, it is driven by a local immune response at the level of the skin.
*   **Major Association:** It has a well-documented clinical association with chronic **[[Hepatitis C|Hepatitis C virus]]** infection.

#### Histopathology
The microscopic examination of a Lichen planus lesion reveals classic and highly tested morphological features occurring at the **dermal-epidermal junction**.

> [!warning] Diagram Alert
> microscopic view of lichen planus demonstrating marked hyperkeratosis focal hypergranulosis saw toothed rete ridges liquefactive degeneration of the basal layer and a dense band like mononuclear infiltrate hugging the epidermis

The hallmark microscopic features include:
1.  **Hyperkeratosis**: Marked thickening of the stratum corneum.
2.  **Hypergranulosis**: Focal thickening of the granular cell layer, which clinically correlates with the white Wickham striae.
3.  **Acanthosis**: Irregular thickening of the epidermis featuring elongated, **"saw-toothed" rete ridges**.
4.  **Liquefactive degeneration**: Destruction, damage, and vacuolization of the basal layer of the epidermis.
5.  **Inflammatory infiltrate**: A dense, continuous, **band-like dermal infiltrate** of mononuclear cells (primarily [[lymphocytes]]) that is sharply demarcated at its lower border and closely hugs the damaged basal layer.

#### Summary of Clinical-Pathological Correlations

| **Clinical Finding** | **Histopathological Counterpart** |
| :--- | :--- |
| Flat-topped, elevated papules | Band-like dermal infiltrate of mononuclear cells and irregular acanthosis |
| Wickham striae (white reticular lines) | Marked hyperkeratosis and focal hypergranulosis |
| Violaceous/Purple color | Dense inflammation and red blood cell extravasation at the dermal-epidermal junction |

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
