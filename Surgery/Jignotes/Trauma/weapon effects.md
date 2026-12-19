---
status: pending
tags: []
subject: Surgery
topic: Trauma
up: 55
---


# Weapon Effects in War Surgery

Understanding weapon effects is fundamental to war surgery. Unlike civilian trauma, which often involves low-energy transfer, war injuries frequently result from high-velocity projectiles and explosives that deliver massive amounts of energy, resulting in unique patterns of tissue destruction, cavitation, and contamination.

## Principles of Ballistics

Ballistics is the science of the motion of projectiles. To manage gunshot wounds effectively, a surgeon must understand the mechanism of wounding through the three phases of ballistics.

### Phases of Ballistics
1.  **[[Internal ballistics]]:** Characterizes the projectile within the weapon during firing.
2.  **[[External ballistics]]:** Characterizes the projectile in free flight (trajectory, wind, drag).
3.  **[[Terminal ballistics]]** (Wound Ballistics): Describes the interaction between the projectile and the target tissue. This interaction and the subsequent transfer of energy cause the injury.

### Kinetic Energy and Injury Potential
The potential for injury is directly related to the **Kinetic Energy (KE)** of the bullet at the moment of impact. The formula is:

$$KE = \frac{1}{2} M V^2$$

*(M = Mass; V = Velocity)*

*   **Velocity** is the most critical factor. Doubling the mass doubles the energy, but doubling the velocity quadruples the energy.
*   Military firearms typically have much higher velocities than civilian handguns, leading to significantly more severe wounds.

---

## Mechanisms of Tissue Injury

When a projectile strikes tissue, damage occurs via three main mechanisms.

### 1. Permanent Cavity (Crushing and Laceration)
*   The projectile crushes tissue as it passes through.
*   This creates a permanent track or hole visible during clinical examination.
*   In low-velocity injuries (e.g., civilian stabbings or low-caliber handguns), damage is mostly restricted to this track.

### 2. Temporary Cavity (Stretch and Compression)
*   High-velocity projectiles transfer massive energy, causing lateral acceleration of tissue away from the bullet's path.
*   This creates a large, fleeting cavity (lasts only milliseconds) that may be **30–40 times** the diameter of the bullet.
*   **Clinical Significance:**
    *   **Distant Damage:** Structures (nerves, vessels, bones) not directly hit by the bullet can be damaged by the shockwave and stretching.
    *   **Suction Effect:** The rapid expansion and collapse of the cavity create a vacuum that sucks clothing, dirt, and bacteria deep into the wound.
    *   **Deceptive Appearance:** The temporary cavity collapses before the patient reaches the surgeon, so the external wound often underestimates the internal destruction.

> [!warning] Diagram Alert
> Cross-section of a high-velocity gunshot wound showing the small permanent tract surrounded by a large area of tissue damage caused by the temporary cavity, with debris sucked into the wound

### 3. Shock Waves
*   Compressive waves travel ahead of the projectile through the tissue.
*   These waves can cause cellular damage and rupture hollow viscera filled with fluid or gas.

---

## Projectile Types and Deformation

The design of the bullet influences energy transfer and wound severity.

| Ammunition Type | Characteristics | Surgical Implication |
| :--- | :--- | :--- |
| **Full metal jacket** | Hard metal coating over a soft core. | Reduces bullet breakdown. Improves penetration but may pass through tissue without transferring all kinetic energy (exit wound present). |
| **Soft tip/Hollow point** | Exposed lead at the tip; flattens/deforms on impact ("mushrooming"). | Increases surface area rapidly. Slows down quickly, transferring maximal energy to tissue. Causes massive local damage but less penetration. |
| **Fragmentation** | Bullet breaks apart upon impact. | Each fragment creates its own wound track, increasing the volume of tissue destruction. |

---

## Blast Injuries

Explosions are the predominant cause of injury in modern warfare (approx. 81% of injuries in recent conflicts). Blast injuries are multifactorial.

### Classification of Blast Effects
1.  **Primary Blast Injury:**
    *   caused by the **blast wave** (overpressure) moving through the body.
    *   Affects gas-containing organs: [[Tympanic membrane]] rupture (most common), Blast lung (pulmonary contusion/hemorrhage), and bowel perforation.
2.  **Secondary Blast Injury:**
    *   Caused by **flying debris** and shrapnel (bomb fragments, glass, stones) energised by the explosion.
    *   Causes penetrating trauma and lacerations.
3.  **Tertiary Blast Injury:**
    *   Occurs when the victim is **thrown** by the blast wind against a solid object (ground, wall).
    *   Causes blunt trauma, fractures, and coup-contrecoup brain injuries.
4.  **Quaternary Blast Injury:**
    *   Miscellaneous injuries not covered above, including **burns**, crush injuries (from building collapse), and inhalation of toxic fumes.

---

## High-Velocity vs. Low-Velocity Injuries

Understanding the velocity helps predict the management strategy.

| Feature | Low-Velocity (e.g., Handgun) | High-Velocity (e.g., Rifle/Military) |
| :--- | :--- | :--- |
| **Energy Transfer** | Low | High |
| **Cavitation** | Minimal/Absent | Significant **Temporary Cavity** |
| **Tissue Death** | Localised to track | Widespread zone of necrotic tissue |
| **Contamination** | Moderate | Severe (sucking action of cavitation) |
| **Fractures** | Direct impact only | Can shatter bone without direct contact |
| **Management** | Often conservative (local cleaning) | **Mandatory** surgical exploration and extensive debridement |

### Mnemonic for Blast Injuries: **P-S-T-Q**
*   **P**rimary: **P**ressure wave (ears, lungs).
*   **S**econdary: **S**hrapnel (penetrating).
*   **T**ertiary: **T**hrown (blunt trauma).
*   **Q**uaternary: **Q**uagmire (burns, smoke, crush).

---

## Surgical Management Principles regarding Weapon Effects

Because of the massive energy transfer and contamination associated with war weapons:

1.  **Exploration:** High-velocity wounds must be explored under anesthesia to assess the true extent of the temporary cavity, which is not visible externally.
2.  **Debridement:** Excision of all dead, devitalized, and contaminated tissue is essential. This removes the medium for bacterial growth (gas gangrene).
    *   **Muscle Viability (The 4 Cs):**
        *   **C**olour (should be beefy red, not dark/grey).
        *   **C**ontractility (should contract on stimulation).
        *   **C**onsistency (should be firm, not mushy).
        *   **C**apacity to bleed (should bleed when cut).
3.  **No Primary Closure:** War wounds are heavily contaminated. They should generally be left open (delayed primary closure) to prevent anaerobic infection (e.g., *Clostridium perfringens*).
4.  **Fasciotomy:** High energy transfer causes massive edema. Prophylactic fasciotomy is often required to prevent [[compartment syndrome]].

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
