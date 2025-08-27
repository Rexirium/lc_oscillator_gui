import numpy as np

class Oscillator:
    def __init__(self, L, R, C, V0, I0):
        self.L = L  # Inductance
        self.R = R  # Resistance
        self.C = C  # Capacitance
        self.V0 = V0  # Initial voltage across capacitor
        self.I0 = I0  # Initial current through inductor
        self.gamma = R / (2 * L)    # Damping factor
        self.omega0 = 1 / np.sqrt(L * C)  # Natural frequency

    def time_evolution(self, t):
        if self.gamma < self.omega0:   # Underdamped
            omega = np.sqrt(self.omega0*self.omega0 - self.gamma*self.gamma)

            A = self.V0 * self.C
            B = (-self.I0 + self.gamma * A) / omega
            D = self.gamma * B + omega * A

            q_t = np.exp(-self.gamma * t) * (A * np.cos(omega * t) + B * np.sin(omega * t))
            u_t = q_t / self.C
            i_t =  np.exp(-self.gamma * t) * (self.I0 * np.cos(omega * t) + D * np.sin(omega * t))
        elif self.gamma == self.omega0:  # Critically damped
            A = self.V0 * self.C
            B = - self.I0 + self.gamma * A

            q_t = (A + B * t) * np.exp(-self.gamma * t)
            u_t = q_t / self.C
            i_t = (self.I0 + self.gamma * B *t) * np.exp(-self.gamma * t)
        else:  # Overdamped
            s1 = -self.gamma + np.sqrt(self.gamma*self.gamma - self.omega0*self.omega0)
            s2 = -self.gamma - np.sqrt(self.gamma*self.gamma - self.omega0*self.omega0)

            A = (self.V0 * self.C * s2 + self.I0) / (s2 - s1)
            B = -(self.I0 + self.V0 * self.C * s1) / (s2 - s1)

            q_t = A * np.exp(s1 * t) + B * np.exp(s2 * t)
            u_t = q_t / self.C
            i_t = -A * s1 * np.exp(s1 * t) - B * s2 * np.exp(s2 * t)

        return q_t, u_t, i_t