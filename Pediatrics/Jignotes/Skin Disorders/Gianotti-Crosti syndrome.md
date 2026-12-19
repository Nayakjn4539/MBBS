---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 538
---

### **Gianotti-Crosti Syndrome**

**Synonyms:** Papular acrodermatitis of childhood.

#### **Etiology and Pathogenesis**
Gianotti-Crosti syndrome is a self-limiting cutaneous response to various viral infections in childhood. 
*   **Viral Associations**: It is classically and most commonly associated with hepatitis B virus (HBV) and [[Epstein-Barr virus]] (EBV). 
*   **Clinical Significance**: In infants and young children, this syndrome may be the major or even the *only* clinical manifestation of a primary [[Hepatitis B|HBV infection]]. 

#### **Clinical Features**
The presentation is highly characteristic and usually allows for a straightforward clinical diagnosis based on the morphology and distribution of the rash. 

*   **Skin Lesions**: 
    *   Presents as multiple, monomorphic, flat-topped or umbilicated erythematous papules.
    *   **Distribution**: Lesions appear symmetrically and predominantly on acral and extensor surfaces. The classic sites of involvement include the face, buttocks, and limbs (specifically the dorsum of the hands and feet).
*   **Mucosal Involvement**: The mucous membranes are characteristically **not affected**.
*   **Systemic Symptoms**: Patients generally present with mild constitutional symptoms (such as low-grade fever or malaise).

| **Affected Areas** | **Unaffected Areas** |
| :--- | :--- |
| Face | Mucous membranes |
| Limbs (especially dorsum of hands) | Trunk (usually spared or minimally involved) |
| Buttocks | |

> [!warning] Diagram Alert
> clinical photograph showing multiple monomorphic flat and umbilicated erythematous papules distributed symmetrically over the dorsae of the hands, limbs, and face

#### **Course and Prognosis**
*   The condition is benign and completely self-limiting.
*   The papular eruption typically fades spontaneously over **3 to 4 weeks**.
*   Resolution is often accompanied by mild desquamation (peeling) of the affected skin.

**Mnemonic to remember Gianotti-Crosti Syndrome:**
**"C-B-A"**
*   **C**heeks and **C**heeks (Involves the face/cheeks and buttocks/cheeks)
*   **B**ugs: Hepatitis **B** and Epstein-**B**arr virus
*   **A**crodermatitis (Papular acrodermatitis of childhood affecting the limbs)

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
