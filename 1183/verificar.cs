#:property PublishAot=false
// Comprobación exhaustiva de prefijos para el problema 1183(i).
// Requiere el SDK de .NET 10. No utiliza paquetes externos.
using System;
using System.Numerics;

static class Verificar
{
    // Una colisión de índices solo expulsa la entrada antigua.
    // La comparación usa siempre los 128 bits de la clave completa.
    const int Bits = 24;
    static readonly UInt128[] clave = new UInt128[1 << Bits];
    static readonly ushort[] valor = new ushort[1 << Bits];
    static readonly long[] hojas = new long[129];
    static long nodos;
    static UInt128 ejemplo;
    static int longitud;
    static int p = 32, q = 25;
    static int deficit, mDeficit;
    static UInt128 palabraDeficit;
    static readonly UInt128 uno = 1;

    // D(X). D(0) = 0 y D({j}) = 1. Los desplazamientos normalizan el mínimo.
    static int D(UInt128 x)
    {
        if (x == 0) return 0;
        x >>= (int)UInt128.TrailingZeroCount(x);
        if (x == 1) return 1;
        ulong marca = unchecked((ulong)x ^ ((ulong)(x >> 64) * 3577UL));
        int pos = (int)(unchecked(marca * 11400714819323198485UL) >> (64 - Bits));
        if (clave[pos] == x) return valor[pos];

        int h = (int)UInt128.Log2(x);
        UInt128 resto = x ^ (uno << h);
        int mejor = D(resto) + 1;
        // Todos los j interiores de X, eliminando el bit menor en cada paso.
        for (UInt128 t = resto ^ uno; t != 0; t &= t - 1)
        {
            int j = (int)UInt128.TrailingZeroCount(t);
            UInt128 inferior = x & ((uno << (j + 1)) - 1);
            UInt128 superior = x >> j;
            mejor = Math.Max(mejor, D(inferior) + D(superior) - 1);
            if (((x >> (h - j)) & uno) != 0)
                mejor = Math.Max(mejor, 2 * D(x & superior));
        }
        clave[pos] = x;
        valor[pos] = (ushort)Math.Min(1000, mejor);
        return valor[pos];
    }

    // Los bits 0,...,m-1 codifican los rangos 0,...,m-1 en orden natural.
    static bool Recorrer(UInt128 rojo, UInt128 azul, int m)
    {
        ++nodos;
        int perdida = p * (m - 1) - q * (D(rojo) + D(azul) - 1);
        if (perdida > deficit) { deficit = perdida; mDeficit = m; palabraDeficit = rojo; }
        if (m >= 2 && perdida <= 0)
        {
            ++hojas[m];
            if (m > longitud) { longitud = m; ejemplo = rojo; }
            return true;
        }
        if (m == 128)
        {
            Console.Error.WriteLine($"Prefijo sin cubrir de longitud {m}, máscara roja {rojo:X}");
            return false;
        }
        UInt128 bit = uno << m;
        return Recorrer(rojo | bit, azul, m + 1) && Recorrer(rojo, azul | bit, m + 1);
    }

    public static int Main(string[] args)
    {
        if (args.Length != 0)
        {
            if (args.Length != 2 || !int.TryParse(args[0], out p) ||
                !int.TryParse(args[1], out q) || p < 1 || p > 10000 || q < 1 || q > 10000)
                throw new ArgumentException("Indique p y q enteros entre 1 y 10000");
        }
        if (!Recorrer(1, 0, 1)) return 1;

        BigInteger peso = 0;
        long total = 0;
        for (int m = 2; m <= longitud; m++)
        {
            peso += (BigInteger)hojas[m] << (longitud - m);
            total += hojas[m];
        }
        if (peso != (BigInteger.One << (longitud - 1)) || nodos != 2 * total - 1)
            throw new InvalidOperationException("Recuento incoherente");

        Console.WriteLine($"p={p}, q={q}, nodos={nodos}, hojas={total}, longitud máxima={longitud}");
        Console.WriteLine($"Suma ponderada={peso}. Ejemplo de máscara roja máxima en hexadecimal={ejemplo:X}");
        Console.WriteLine($"Déficit máximo={deficit}, longitud={mDeficit}, máscara roja={palabraDeficit:X}");
        Console.WriteLine("Recuento de hojas por longitud, empezando en m=2");
        Console.WriteLine(string.Join(",",hojas[2..(longitud+1)]));
        return 0;
    }
}
